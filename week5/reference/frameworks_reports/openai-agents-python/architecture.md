# OpenAI Agents SDK Architecture

## PRD 연결점

OpenAI Agents SDK는 Chapter 2의 공통 루프를 가장 직접적으로 보여준다. `Agent`가 로컬 `FunctionTool`과 MCP 서버를 보유하고, `Runner`/`AgentRunner`가 모델 호출과 툴 실행을 반복한다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Agent와 MCP 부착 | `frameworks/openai-agents-python/src/agents/agent.py:157`, `:171`, `:182`, `:185`, `:197`, `:223` |
| 툴 객체 | `frameworks/openai-agents-python/src/agents/tool.py:261`, `:282`, `:1679` |
| 실행 루프 | `frameworks/openai-agents-python/src/agents/run.py:193`, `:428` |
| 턴 해석 | `frameworks/openai-agents-python/src/agents/run_internal/turn_resolution.py:547` |
| 툴 실행 | `frameworks/openai-agents-python/src/agents/run_internal/tool_execution.py:1873` |
| MCP 서버 | `frameworks/openai-agents-python/src/agents/mcp/server.py:223`, `:281`, `:1044`, `:1165`, `:1300` |
| MCP 라이프사이클 | `frameworks/openai-agents-python/src/agents/mcp/manager.py:108` |

## 런타임 객체 모델

- `AgentBase`/`Agent`는 `tools`, `mcp_servers`, `mcp_config`를 가진다.
- `FunctionTool`은 함수 시그니처/스키마/호출 콜백을 모델 노출용 툴 객체로 감싼다.
- `MCPServer` 계열은 stdio, SSE, streamable HTTP 연결을 추상화하고 `list_tools()`로 MCP 툴 정의를 가져온다.
- `get_mcp_tools()`와 `get_all_tools()`가 MCP 툴을 SDK 내부 툴 표면으로 합쳐 모델 요청에 전달한다.
- `Runner`/`AgentRunner`는 턴 상태, 모델 응답, 툴 호출 결과를 이어 붙이는 제어 루프다.
- `ModelResponse`, `ToolCallItem`, 툴 출력 item이 대화 히스토리의 교환 단위다.

## 툴 호출 시퀀스

1. 사용자는 `Agent(tools=[...], mcp_servers=[...])`를 구성한다.
2. 실행 시 `Agent.get_all_tools()`가 로컬 `FunctionTool`과 MCP에서 변환된 툴을 병합한다.
3. `Runner`/`AgentRunner`가 모델 어댑터에 툴 정의를 포함한 요청을 보낸다.
4. 모델 응답이 툴 호출 item을 포함하면 `turn_resolution.execute_tools_and_side_effects()`가 해당 턴을 툴 실행 단계로 넘긴다.
5. `tool_execution.execute_function_tool_calls()`가 enabled tool 필터링, 승인, 가드레일, 실제 invoke를 처리한다.
6. 실행 결과는 툴 출력 item으로 히스토리에 주입되고 다음 모델 턴의 입력이 된다.

## PRD 관찰점

- MCP는 별도 실행 경로가 아니라 `FunctionTool`과 같은 모델 노출 표면으로 합류한다.
- 승인/정책은 툴 실행 직전의 turn resolution 단계에 위치한다.
- MCP 연결은 `MCPServerManager` 또는 명시적 connect/cleanup 라이프사이클을 가진다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 SDK가 해주는 것

| 구분 | 개발자가 제공 | SDK 런타임이 생성/관리 |
| --- | --- | --- |
| Agent 구성 | `Agent(name=..., tools=[...], mcp_servers=[...], mcp_config=...)` | `Agent.get_all_tools()`로 로컬 tool과 MCP tool을 합친다. |
| Context | run 호출 시 넘기는 context/deps, 필요하면 MCP server lifecycle | `RunContextWrapper`를 tool enable check, MCP tool conversion, tool execution에 전달한다. |
| Tool | `@function_tool` 또는 `FunctionTool`, MCP server instance | 모델용 tool schema, `ToolRunFunction`, `FunctionToolResult`, guardrail 결과를 만든다. |
| History | 최초 입력, handoff/config | `Runner`가 `ModelResponse`, `ToolCallItem`, tool output item을 누적한다. |

### 객체 포함 관계

- User code
  - `Agent`
    - `tools: list[Tool]`
    - `mcp_servers: list[MCPServer]`
    - `mcp_config: MCPConfig`
  - `Runner` / `AgentRunner`
    - `RunContextWrapper`
    - `RunConfig`
    - `ModelResponse` history
    - `ToolRunFunction` list

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 핵심 필드/의미 |
| --- | --- | --- |
| `AgentBase` | user -> SDK | `name`, `tools`, `mcp_servers`, `mcp_config` |
| `Tool` / `FunctionTool` | user/MCP -> model adapter | tool name, description, params schema, invocation callback |
| `ToolRunFunction` | model response parser -> tool executor | model이 요청한 tool name/arguments/call id |
| `FunctionToolResult` | tool executor -> turn resolver/history | tool call 결과와 guardrail 결과 |
| `RunContextWrapper` | runner -> tool/MCP/guardrail | user context와 현재 agent run 상태 |

### 코드 스니펫

`AgentBase`가 개발자 입력과 MCP 부착점을 같은 객체 안에 둔다.

```python
# frameworks/openai-agents-python/src/agents/agent.py:156
@dataclass
class AgentBase(Generic[TContext]):
    name: str
    tools: list[Tool] = field(default_factory=list)
    mcp_servers: list[MCPServer] = field(default_factory=list)
    mcp_config: MCPConfig = field(default_factory=lambda: MCPConfig())
```

MCP tool은 매 run마다 agent tool surface에 합쳐진다.

```python
# frameworks/openai-agents-python/src/agents/agent.py:185
async def get_mcp_tools(self, run_context: RunContextWrapper[TContext]) -> list[Tool]:
    return await MCPUtil.get_all_function_tools(
        self.mcp_servers, convert_schemas_to_strict, run_context, self,
        failure_error_function=failure_error_function,
    )
```

모델 출력에서 만들어진 tool run은 approval/guardrail executor로 이동한다.

```python
# frameworks/openai-agents-python/src/agents/run_internal/tool_execution.py:1873
async def execute_function_tool_calls(
    *, bindings: AgentBindings[Any], tool_runs: list[ToolRunFunction],
    hooks: RunHooks[Any], context_wrapper: RunContextWrapper[Any], config: RunConfig,
) -> tuple[list[FunctionToolResult], list[ToolInputGuardrailResult], list[ToolOutputGuardrailResult]]:
    return await _FunctionToolBatchExecutor(...).execute()
```

### 입력에서 출력까지

1. 개발자는 `Agent`에 tools와 MCP servers를 넣는다.
2. SDK는 run 시작 시 `RunContextWrapper`를 만들고 `get_all_tools()`로 model-visible tool list를 만든다.
3. 모델은 tool schema를 보고 tool call을 출력한다.
4. SDK parser는 tool call을 `ToolRunFunction`으로 정규화한다.
5. executor가 approval/guardrail/hook을 처리하고 실제 tool callback 또는 MCP call을 실행한다.
6. 결과는 `FunctionToolResult`와 run item으로 history에 들어가 다음 model call의 context가 된다.

### Context management 관점

개발자가 context 객체와 MCP lifecycle을 제공하지만, context를 언제 tool/MCP/guardrail에 주입하고 tool result를 언제 history에 되돌릴지는 SDK가 관리한다. 즉 개발자는 “무엇을 사용할 수 있는지”를 선언하고, SDK는 “그 선언을 매 turn의 model context와 tool execution context에 연결”한다.
