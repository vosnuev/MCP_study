# AutoGen Architecture

## PRD 연결점

AutoGen은 Core의 `Tool`/`Workbench`, AgentChat의 `AssistantAgent`, Ext의 MCP workbench가 계층화되어 있다. Chapter 2의 dispatcher는 workbench lookup과 tool execution event로 드러나며, MCP는 workbench 또는 adapter로 일반 툴 실행 경로에 붙는다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| BaseTool | `frameworks/autogen/python/packages/autogen-core/src/autogen_core/tools/_base.py:41`, `:96` |
| FunctionTool | `frameworks/autogen/python/packages/autogen-core/src/autogen_core/tools/_function_tool.py:20`, `:30`, `:105` |
| Workbench | `frameworks/autogen/python/packages/autogen-core/src/autogen_core/tools/_workbench.py:39`, `:78` |
| Model client | `frameworks/autogen/python/packages/autogen-core/src/autogen_core/models/_model_client.py:209` |
| Core caller loop | `frameworks/autogen/python/packages/autogen-core/src/autogen_core/tool_agent/_caller_loop.py:16` |
| AssistantAgent | `frameworks/autogen/python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py:90`, `:901`, `:1109`, `:1149`, `:1182`, `:1196`, `:1234`, `:1536`, `:1577` |
| AgentChat messages | `frameworks/autogen/python/packages/autogen-agentchat/src/autogen_agentchat/messages.py:445`, `:490` |
| MCP extension | `frameworks/autogen/python/packages/autogen-ext/src/autogen_ext/tools/mcp/_workbench.py:47`, `:274`, `:314`, `:460` |
| MCP adapters | `frameworks/autogen/python/packages/autogen-ext/src/autogen_ext/tools/mcp/_base.py:29`, `:57`, `_factory.py:10` |

## 런타임 객체 모델

- `BaseTool`/`FunctionTool`는 Pydantic args model과 schema를 가지고 `run_json()`으로 JSON 입력을 검증/실행한다.
- `Workbench`는 여러 툴을 담고 `list_tools()`/`call_tool()` 표면을 제공한다.
- `AssistantAgent`는 모델 클라이언트, workbench 목록, 메시지 이벤트 스트림을 보유한다.
- `ToolCallRequestEvent`와 `ToolCallExecutionEvent`가 tool request/result를 AgentChat 이벤트로 노출한다.
- `McpWorkbench`는 MCP 세션을 시작하고 MCP `list_tools`/`call_tool`을 workbench 인터페이스로 감싼다.

## 툴 호출 시퀀스

1. `AssistantAgent`가 static tools를 workbench로 감싸거나 외부 workbench를 직접 받는다.
2. 모델 호출 전에 workbench들이 툴 schema를 제공한다.
3. 모델이 `FunctionCall` 목록을 반환하면 agent가 `ToolCallRequestEvent`를 발생시킨다.
4. 각 call은 `_execute_tool_call()`에서 해당 workbench를 찾아 `call_tool()`로 실행된다.
5. 결과는 `ToolCallExecutionEvent`로 흘러가고, 설정에 따라 reflection 모델 턴 또는 summary message로 이어진다.
6. MCP 사용 시 `McpWorkbench.start()`가 연결을 열고, `list_tools()`/`call_tool()`이 MCP 서버에 위임된다.

## PRD 관찰점

- AutoGen의 핵심 단위는 tool registry보다 `Workbench`다.
- 이벤트 모델이 강해 툴 호출 요청과 실행 결과가 사용자/상위 런타임에 명시적으로 관찰된다.
- MCP는 workbench로 붙이면 agent 내부에서 로컬 툴과 같은 실행 표면을 가진다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 AutoGen이 해주는 것

| 구분 | 개발자가 제공 | AutoGen이 생성/관리 |
| --- | --- | --- |
| Agent | `AssistantAgent(name, model_client, tools, workbench, model_context, memory, system_message)` | event stream, tool loop, reflection/summary |
| Tool surface | `BaseTool`, callable, `Workbench`, `McpWorkbench` | `ToolSchema`, workbench lookup, `FunctionExecutionResult` |
| Context | `ChatCompletionContext`, memory, handoffs | inner messages, `ToolCallRequestEvent`, `ToolCallExecutionEvent` |
| MCP | `McpWorkbench(server_params)` 또는 adapter | `list_tools()` schema conversion, `call_tool()` dispatch |

### 객체 포함 관계

- `AssistantAgent`
  - `_model_client`
  - `_memory`
  - tools converted to workbench or explicit workbench list
  - `_model_context`
  - handoff tools
- `Workbench`
  - `list_tools()`
  - `call_tool(name, arguments)`
- `McpWorkbench`
  - actor/client session
  - MCP tool overrides

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `ToolSchema` | workbench -> model client | name, description, parameters |
| `FunctionCall` | model client -> AssistantAgent | name, arguments, id |
| `ToolCallRequestEvent` | AssistantAgent -> observers | content=list of function calls, usage |
| `FunctionExecutionResult` | workbench -> AssistantAgent | call id, content/error |
| `ToolCallExecutionEvent` | AssistantAgent -> observers/context | tool execution results |

### 코드 스니펫

개발자는 agent constructor에서 tools와 workbench 둘 중 하나 또는 둘 다를 제공한다.

```python
# frameworks/autogen/.../_assistant_agent.py:724
def __init__(self, name: str, model_client: ChatCompletionClient, *,
             tools: list[BaseTool | Callable] | None = None,
             workbench: Workbench | Sequence[Workbench] | None = None,
             model_context: ChatCompletionContext | None = None,
             memory: Sequence[Memory] | None = None):
```

모델이 함수 호출을 반환하면 AutoGen은 request event를 먼저 만든 뒤 실행한다.

```python
# frameworks/autogen/.../_assistant_agent.py:1177
assert isinstance(current_model_result.content, list)
tool_call_msg = ToolCallRequestEvent(content=current_model_result.content,
                                     source=agent_name,
                                     models_usage=current_model_result.usage)
```

MCP workbench는 MCP `list_tools` 결과를 AutoGen `ToolSchema`로 변환한다.

```python
# frameworks/autogen/.../mcp/_workbench.py:274
async def list_tools(self) -> list[ToolSchema]:
    result_future = await self._actor.call("list_tools", None)
    list_tool_result = await result_future
    schema.append(ToolSchema(name=name, description=description, parameters=parameters))
```

### 입력에서 출력까지

1. 개발자는 model client와 tools/workbench를 agent에 넣는다.
2. AutoGen은 workbench의 `list_tools()`로 tool schema를 모델에 전달한다.
3. 모델은 `FunctionCall` list를 반환한다.
4. agent는 `ToolCallRequestEvent`를 emit해 관찰 가능하게 만든다.
5. `_execute_tool_call()`이 올바른 workbench의 `call_tool()`을 호출한다.
6. 결과는 execution event로 남고, 설정에 따라 reflection turn 또는 summary message로 들어간다.

### Context management 관점

사용자는 `model_context`와 memory를 제공할 수 있다. AutoGen은 tool request/result를 inner messages와 events로 유지하고, reflection을 켜면 tool result를 다음 model call의 근거로 다시 사용한다.
