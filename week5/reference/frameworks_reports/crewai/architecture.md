# CrewAI Architecture

## PRD 연결점

CrewAI는 `Crew -> Task -> Agent -> CrewAgentExecutor`로 이어지는 orchestration 레이어가 강하다. Chapter 2의 모델 루프는 executor 내부에 있으며, MCP는 `Agent.mcps`에서 `MCPToolResolver`를 통해 `BaseTool`/`MCPNativeTool`로 변환되어 같은 툴 표면에 들어간다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Agent | `frameworks/crewai/lib/crewai/src/crewai/agent/core.py:156`, `:715`, `:821`, `:999`, `:1484`, `:1802` |
| Crew | `frameworks/crewai/lib/crewai/src/crewai/crew.py:158`, `:899`, `:1397`, `:1401`, `:1441` |
| Task | `frameworks/crewai/lib/crewai/src/crewai/task.py:106`, `:744` |
| Executor | `frameworks/crewai/lib/crewai/src/crewai/agents/crew_agent_executor.py:93`, `:192`, `:290`, `:311`, `:447` |
| BaseTool | `frameworks/crewai/lib/crewai/src/crewai/tools/base_tool.py:102` |
| ToolUsage | `frameworks/crewai/lib/crewai/src/crewai/tools/tool_usage.py:73`, `:454` |
| MCP resolver | `frameworks/crewai/lib/crewai/src/crewai/mcp/tool_resolver.py:46`, `:69`, `:315` |
| MCP native tool | `frameworks/crewai/lib/crewai/src/crewai/tools/mcp_native_tool.py:16`, `:57`, `:86` |
| MCP client | `frameworks/crewai/lib/crewai/src/crewai/mcp/client.py:56` |

## 런타임 객체 모델

- `Crew`는 agent, task, process, memory, cache, function-calling LLM 설정을 가진 상위 orchestrator다.
- `Task`는 실행할 agent와 expected output을 연결한다.
- `Agent`는 LLM, tools, knowledge, MCP 설정(`mcps`)을 가지고 executor를 만든다.
- `CrewAgentExecutor`는 ReAct 또는 provider-native tool calling loop를 실행한다.
- `ToolUsage`는 tool lookup, cache, usage/event 기록, 실제 call을 감싼다.
- `MCPToolResolver`는 MCP 서버 설정을 해석해 `MCPNativeTool` 또는 wrapper tool로 변환한다.

## 툴 호출 시퀀스

1. `Crew.kickoff()`가 process 방식에 따라 task를 순차/계층적으로 실행한다.
2. `Task._execute_core()`가 담당 agent의 `execute_task()`를 호출한다.
3. `Agent.create_agent_executor()`가 prompt, tools, MCP-resolved tools를 executor에 전달한다.
4. `CrewAgentExecutor.invoke()`가 모델 응답을 반복 처리한다.
5. native tool call 또는 ReAct action이 발견되면 executor가 `ToolUsage`를 통해 tool을 실행한다.
6. MCP tool이면 `MCPNativeTool`이 MCP client로 `call_tool`을 호출하고 결과를 executor 루프에 반환한다.

## PRD 관찰점

- CrewAI는 tool loop보다 task/crew orchestration이 외부를 감싼다.
- MCP는 agent 구성의 `mcps`에서 tool resolver를 거쳐 일반 `BaseTool` 표면으로 합류한다.
- `MCPNativeTool`은 호출마다 client를 생성/해제하는 패턴을 사용해 동시성 안전성을 확보한다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 CrewAI가 해주는 것

| 구분 | 개발자가 제공 | CrewAI가 생성/관리 |
| --- | --- | --- |
| Crew/Task | `Crew(agents, tasks, process, memory)`, `Task(description, expected_output, agent)` | sequential/hierarchical process, task execution order |
| Agent | role, goal, backstory, llm, tools, knowledge, `mcps` | prompt assembly, executor creation, iteration limits |
| Tool/MCP | `BaseTool` list, MCP server refs | `MCPToolResolver`, `MCPNativeTool`, `ToolUsage` |
| Context | task prompt, agent memory/knowledge, crew memory/cache | executor messages, ReAct scratchpad/native tool messages |

### 객체 포함 관계

- `Crew`
  - agents
  - tasks
  - process/memory/cache
- `Task`
  - selected `Agent`
  - task description/output schema
- `Agent`
  - llm/function_calling_llm
  - tools
  - `mcps`
  - `CrewAgentExecutor`
- `CrewAgentExecutor`
  - messages
  - tool surface
  - native/ReAct loop

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `Agent` pydantic model | developer -> CrewAI | role, goal, llm, tools, mcps, knowledge |
| `BaseTool` | developer/MCP resolver -> executor | name, description, args_schema, `_run` |
| native tool call | LLM -> executor | function name and JSON args |
| ReAct action text | LLM -> parser/executor | Action, Action Input |
| tool observation | `ToolUsage` -> executor messages | result text/error/cache metadata |

### 코드 스니펫

Agent 모델에 개발자 설정과 MCP 설정이 함께 들어간다.

```python
# frameworks/crewai/lib/crewai/src/crewai/agent/core.py:156
class Agent(BaseAgent):
    llm: str | BaseLLM | None = Field(...)
    function_calling_llm: str | BaseLLM | None = Field(...)
    tools: Tools at agents disposal
    mcps: List of MCP server references for tool integration
```

executor는 provider native tool calling 지원 여부로 루프를 고른다.

```python
# frameworks/crewai/lib/crewai/src/crewai/agents/crew_agent_executor.py:299
use_native_tools = (
    hasattr(self.llm, "supports_function_calling")
    and self.llm.supports_function_calling()
    and self.original_tools
)
if use_native_tools:
    return self._invoke_loop_native_tools()
return self._invoke_loop_react()
```

MCP tool은 `BaseTool`처럼 보이지만 내부에서 MCP client를 만든다.

```python
# frameworks/crewai/lib/crewai/src/crewai/tools/mcp_native_tool.py:26
class MCPNativeTool(BaseTool):
    def __init__(self, client_factory, tool_name, tool_schema, server_name, original_tool_name=None):
        prefixed_name = f"{server_name}_{tool_name}"
        super().__init__(name=prefixed_name, description=tool_schema.get("description", ...))
```

### 입력에서 출력까지

1. 개발자는 Crew/Task/Agent에 role, goal, prompt, tools, `mcps`를 선언한다.
2. CrewAI가 task 실행 시 Agent executor를 만든다.
3. Agent는 MCP resolver로 MCP server refs를 `BaseTool` 표면으로 바꾼다.
4. executor는 native function calling 또는 ReAct text loop로 LLM을 호출한다.
5. tool call/action이 나오면 `ToolUsage`가 tool을 찾고 실행한다.
6. result observation이 executor messages에 들어가 다음 LLM iteration의 context가 된다.

### Context management 관점

CrewAI의 context는 Crew/Task/Agent prompt, memory, knowledge가 합쳐진다. 개발자는 high-level 역할과 작업을 정의하고, CrewAI는 executor 내부에서 이 정보를 메시지와 scratchpad/native tool result로 유지한다.
