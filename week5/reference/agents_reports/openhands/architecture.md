# OpenHands Architecture

## PRD 연결점

이 소스 스냅샷에서 MCP-facing path는 event/action/observation 모델과 LLM function-calling layer에 분산되어 있다. Chapter 4 관점에서는 MCP tools를 LLM tool schema로 변환하고, 모델 tool call을 `MCPAction`으로 실행해 `MCPObservation`으로 되돌리는 구조다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Event stream | `agents/openhands/openhands/events/stream.py:43` |
| MCP action | `agents/openhands/openhands/events/action/mcp.py:9` |
| MCP observation | `agents/openhands/openhands/events/observation/mcp.py:9` |
| MCP client | `agents/openhands/openhands/mcp/client.py:20`, `:27`, `:56`, `:125`, `:149`, `:173` |
| MCP tool wrapper | `agents/openhands/openhands/mcp/tool.py:5` |
| MCP utils | `agents/openhands/openhands/mcp/utils.py:25`, `:60`, `:139`, `:190`, `:219`, `:235`, `:251`, `:260` |
| MCP config | `agents/openhands/openhands/core/config/mcp_config.py` |
| Message tool calls | `agents/openhands/openhands/core/message.py:68`, `:70`, `:144` |
| LLM function calling | `agents/openhands/openhands/llm/llm.py:65`, `:96`, `:241`, `:252`, `:288`, `:364`, `:554`, `:605`, `:840` |
| Action enum | `agents/openhands/openhands/core/schema/action.py:52` |

## 런타임 객체 모델

- `LLM`는 function calling 지원 여부를 추적하고 tool schema를 completion request에 넣는다.
- `Message`는 `tool_calls` 필드를 보존해 모델 tool call payload를 전달한다.
- `MCPClient`는 remote/stdio MCP server 연결, discovered tool cache, `call_tool`을 담당한다.
- `convert_mcp_clients_to_tools()`와 `fetch_mcp_tools_from_config()`는 MCP clients를 model-visible tool schema로 변환한다.
- `MCPAction`은 모델이 요청한 MCP call을 이벤트 액션으로 표현하고, `MCPObservation`은 실행 결과를 이벤트 stream에 되돌린다.

## 툴/MCP 호출 시퀀스

1. config에서 MCP server 목록을 읽고 `create_mcp_clients()`로 clients를 만든다.
2. `fetch_mcp_tools_from_config()` 또는 `convert_mcp_clients_to_tools()`가 MCP tools를 LLM tool schema로 변환한다.
3. `LLM.completion()`이 function-calling tools를 포함해 모델 요청을 보낸다.
4. 모델 응답의 tool call은 OpenHands action schema에서 `call_tool_mcp`로 매핑된다.
5. runtime dispatcher가 `call_tool_mcp()`를 호출해 matching MCP client/tool을 찾는다.
6. 실행 결과는 `MCPObservation`으로 event stream에 기록되어 다음 agent step의 context가 된다.

## PRD 관찰점

- OpenHands는 action/observation event model이 중심이므로 result injection은 message append보다 observation 기록으로 설명하는 편이 정확하다.
- MCP tool schema 변환과 실제 call dispatch가 `mcp/utils.py`에 분리되어 있다.
- LLM layer는 provider function-calling을 활성화하고 tool call payload를 message에 유지하는 역할을 한다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 OpenHands가 해주는 것

| 구분 | 사용자가 제공 | OpenHands 런타임이 생성/관리 |
| --- | --- | --- |
| Task/context | user task, conversation id, config | `EventStream`, actions/observations, LLM messages |
| MCP | `MCPConfig` with stdio/remote servers | `MCPClient` list, tool schema conversion, call dispatch |
| Tool call | model tool call payload | `MCPAction`, `call_tool_mcp`, `MCPObservation` |
| History | event stream state | observations become next agent context |

### 객체 포함 관계

- `EventStream`
  - actions
  - observations
- `LLM`
  - messages
  - function-calling tools
- `MCPClient`
  - tool collection
  - server transport
- `MCPAction`
  - name
  - arguments

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| ChatCompletionToolParam dict | MCP tool wrapper -> LLM | type/function/name/parameters |
| `Message.tool_calls` | LLM -> action parser | OpenAI-compatible tool call list |
| `MCPAction` | parser/runtime -> MCP dispatcher | name, arguments, thought, action=`call_tool_mcp` |
| `MCPObservation` | MCP dispatcher -> event stream | content JSON, name, arguments |
| `ErrorObservation` | dispatcher -> event stream | error text when no client/timeout |

### 코드 스니펫

MCP clients의 tools는 LLM tool parameter dict로 변환된다.

```python
# agents/openhands/openhands/mcp/utils.py:25
def convert_mcp_clients_to_tools(mcp_clients: list[MCPClient] | None) -> list[dict]:
    all_mcp_tools = []
    for client in mcp_clients:
        for tool in client.tools:
            all_mcp_tools.append(tool.to_param())
    return all_mcp_tools
```

MCPAction은 모델 tool call을 OpenHands action으로 표현하는 DTO다.

```python
# agents/openhands/openhands/events/action/mcp.py:8
@dataclass
class MCPAction(Action):
    name: str
    arguments: dict[str, Any] = field(default_factory=dict)
    action: str = ActionType.MCP
```

실행 시 tool name을 가진 client를 찾아 observation으로 돌려준다.

```python
# agents/openhands/openhands/mcp/utils.py:190
async def call_tool_mcp(mcp_clients: list[MCPClient], action: MCPAction) -> Observation:
    for client in mcp_clients:
        if action.name in [tool.name for tool in client.tools]:
            matching_client = client
    response = await matching_client.call_tool(action.name, action.arguments)
    return MCPObservation(content=json.dumps(response.model_dump(mode='json')), name=action.name, arguments=action.arguments)
```

### 입력에서 출력까지

1. config에서 MCP clients를 만든다.
2. MCP tools를 ChatCompletion tool schema dict로 변환해 LLM 요청에 넣는다.
3. 모델은 `Message.tool_calls`를 반환한다.
4. runtime parser가 MCP tool call을 `MCPAction`으로 만든다.
5. dispatcher가 matching MCP client를 찾아 `call_tool()`을 실행한다.
6. `MCPObservation`이 event stream에 기록되어 다음 agent step의 context가 된다.

### Context management 관점

OpenHands는 event sourcing에 가깝다. 사용자의 task와 모델/tool 결과가 action/observation stream으로 쌓이고, LLM layer는 이 event-derived state를 메시지로 재구성한다.
