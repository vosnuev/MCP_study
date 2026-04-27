# Google ADK Python Architecture

## PRD 연결점

ADK는 `LlmAgent`, `BaseTool`, `BaseToolset`, `LlmFlow`, `Event`로 구성된 툴 호출 흐름을 가진다. MCP는 `McpToolset`이라는 `BaseToolset` 구현체로 붙고, 발견된 MCP 툴은 `McpTool` wrapper로 모델에 노출된다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| LlmAgent | `frameworks/adk-python/src/google/adk/agents/llm_agent.py:139`, `:195` |
| BaseTool | `frameworks/adk-python/src/google/adk/tools/base_tool.py:47`, `:96` |
| FunctionTool | `frameworks/adk-python/src/google/adk/tools/function_tool.py:39`, `:160` |
| Runner | `frameworks/adk-python/src/google/adk/runners.py:112`, `:502` |
| LLM flow | `frameworks/adk-python/src/google/adk/flows/llm_flows/base_llm_flow.py:462`, `:803`, `:1111` |
| Function call handling | `frameworks/adk-python/src/google/adk/flows/llm_flows/functions.py:349`, `:367`, `:437` |
| BaseToolset | `frameworks/adk-python/src/google/adk/tools/base_toolset.py:63`, `:88`, `:168` |
| MCP toolset | `frameworks/adk-python/src/google/adk/tools/mcp_tool/mcp_toolset.py:66`, `:330`, `:424`, `:490` |
| MCP tool | `frameworks/adk-python/src/google/adk/tools/mcp_tool/mcp_tool.py:127`, `:296`, `:414` |

## 런타임 객체 모델

- `LlmAgent`는 model, instruction, tool/toolset 목록을 가진다.
- `BaseTool.process_llm_request()`는 `LlmRequest`에 function declaration을 추가한다.
- `Runner`는 session과 agent를 묶어 `run_async()`로 event stream을 생성한다.
- `BaseLlmFlow`는 request 생성, 모델 호출, function call 후처리를 담당한다.
- `McpToolset`은 MCP session에서 `list_tools()`를 호출하고 각 tool을 `McpTool`로 감싼다.
- `McpTool.run_async()`는 `session.call_tool(...)`을 호출해 MCP 결과를 ADK tool response로 변환한다.

## 툴 호출 시퀀스

1. 사용자는 `LlmAgent(tools=[...])`에 callable, `BaseTool`, `BaseToolset`을 넘긴다.
2. flow가 `LlmRequest`를 만들 때 각 tool이 function declaration을 주입한다.
3. 모델 응답에 function call이 있으면 `_postprocess_handle_function_calls_async()`가 후처리로 넘긴다.
4. `handle_function_calls_async()`가 call 목록을 병렬/순차로 실행한다.
5. `_execute_single_function_call_async()`가 `ToolContext`를 만들고 callback/policy를 거친 뒤 tool을 호출한다.
6. function response는 `Event`로 생성되어 다음 LLM 요청에 들어간다.

## PRD 관찰점

- ADK는 request mutation 방식으로 툴 declaration을 주입한다.
- MCP는 toolset 레벨에서 discovery되고 tool wrapper 레벨에서 call이 위임된다.
- 결과 주입 단위가 message보다 `Event`에 가깝다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 ADK가 해주는 것

| 구분 | 개발자가 제공 | ADK가 생성/관리 |
| --- | --- | --- |
| Agent | `LlmAgent(model, instruction, static_instruction, tools)` | agent tree inheritance, invocation context, flow events |
| Tool | callable, `BaseTool`, `BaseToolset`, `McpToolset` | function declaration, `ToolContext`, function response `Event` |
| Context | session state, instruction placeholders, readonly context | `LlmRequest`, `InvocationContext`, `ToolContext` |
| MCP | MCP server params/toolset config | MCP session manager, `McpTool` wrappers, `session.call_tool` |

### 객체 포함 관계

- `Runner`
  - session service/context
  - root `LlmAgent`
- `LlmAgent`
  - `model`
  - `instruction`/`static_instruction`
  - tools and toolsets
- `BaseLlmFlow`
  - `LlmRequest`
  - model response event
  - function call handler

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `FunctionDeclaration` | `BaseTool._get_declaration()` -> `LlmRequest.config` | name, description, parameters |
| `types.FunctionCall` | model event -> function handler | name, args, id |
| `ToolContext` | function handler -> tool | invocation/session state, callbacks, auth |
| `Event` | tool handler -> flow/session | function response content |
| `McpTool` | `McpToolset.get_tools()` -> agent tool list | wrapped MCP schema and session manager |

### 코드 스니펫

`LlmAgent`에서 개발자가 주는 prompt/context 관련 값이 분리되어 있다.

```python
# frameworks/adk-python/src/google/adk/agents/llm_agent.py:204
model: Union[str, BaseLlm] = ''
instruction: Union[str, InstructionProvider] = ''
static_instruction: Optional[types.ContentUnion] = None
```

`BaseTool`은 모델 선언과 실제 실행을 나누어 가진다.

```python
# frameworks/adk-python/src/google/adk/tools/base_tool.py:68
def __init__(self, *, name, description, is_long_running=False, custom_metadata=None):
    self.name = name
    self.description = description
async def run_async(self, *, args: dict[str, Any], tool_context: ToolContext) -> Any:
    ...
```

함수 호출은 병렬 task로 실행되고 response event로 병합된다.

```python
# frameworks/adk-python/src/google/adk/flows/llm_flows/functions.py:349
async def handle_function_calls_async(invocation_context, function_call_event, tools_dict, ...):
    function_calls = function_call_event.get_function_calls()
    return await handle_function_call_list_async(invocation_context, function_calls, tools_dict, ...)
```

MCP toolset은 MCP `list_tools()`를 `MCPTool` wrapper로 바꾼다.

```python
# frameworks/adk-python/src/google/adk/tools/mcp_tool/mcp_toolset.py:343
tools_response = await self._execute_with_session(lambda session: session.list_tools(), ...)
for tool in tools_response.tools:
    mcp_tool = MCPTool(mcp_tool=tool, mcp_session_manager=self._mcp_session_manager, ...)
```

### 입력에서 출력까지

1. 개발자는 `LlmAgent`에 instructions와 tools/toolsets를 넣는다.
2. ADK flow는 tools에서 function declarations를 뽑아 `LlmRequest`에 넣는다.
3. 모델 응답 event에서 function calls를 추출한다.
4. handler가 `ToolContext`를 만들고 tool callback 또는 `McpTool.run_async()`를 호출한다.
5. tool response event가 session/flow에 추가된다.
6. 다음 model call은 이전 event와 session state를 context로 사용한다.

### Context management 관점

ADK는 session state와 invocation context를 중심으로 context를 관리한다. 개발자는 instruction placeholder와 session state를 설계하고, ADK는 그 state를 `ToolContext`와 `LlmRequest`에 연결한다.
