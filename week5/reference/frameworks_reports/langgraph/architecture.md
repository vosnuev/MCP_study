# LangGraph Architecture

## PRD 연결점

LangGraph는 Chapter 2의 공통 패턴을 그래프 런타임으로 일반화한다. `StateGraph`가 노드/엣지를 컴파일하고 `Pregel` 런타임이 상태 전파를 수행하며, prebuilt `ToolNode`가 agentic tool dispatch를 담당한다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| StateGraph | `frameworks/langgraph/libs/langgraph/langgraph/graph/state.py:117`, `:295`, `:805`, `:859`, `:1055`, `:1213` |
| Pregel runtime | `frameworks/langgraph/libs/langgraph/langgraph/pregel/main.py:354`, `:2468`, `:3255`, `:3425` |
| ToolNode | `frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py:284`, `:620`, `:791`, `:826`, `:1012`, `:1159`, `:1266`, `:1561`, `:1642` |
| Interrupt/HITL | `frameworks/langgraph/libs/langgraph/langgraph/types.py:446`, `:554`, `:575`, `:654`, `:706` |

## 런타임 객체 모델

- `StateGraph`는 state schema, node, edge, conditional edge를 선언하는 builder다.
- `CompiledStateGraph`/`Pregel`은 그래프를 실행 가능한 런타임으로 바꾼다.
- `ToolNode`는 tool registry, state/store/runtime injection, 병렬 실행, error handling을 포함한다.
- `ToolCallWithContext`와 `ToolRuntime`은 툴 호출에 state, store, config, tool call id를 주입한다.
- `Command`, `Send`, `Interrupt`는 툴 결과가 단순 메시지 이상으로 그래프 제어 흐름을 바꿀 수 있게 한다.

## 툴 호출 시퀀스

1. agent graph는 보통 `model` 노드, `tools_condition`, `ToolNode`, 다시 `model`로 가는 edge로 구성된다.
2. `StateGraph.compile()`이 graph definition을 `CompiledStateGraph`로 만든다.
3. `Pregel.invoke()`/`stream()`이 state를 흘리며 모델 노드를 실행한다.
4. 모델이 `AIMessage.tool_calls`를 만들면 `tools_condition`이 `ToolNode`로 라우팅한다.
5. `ToolNode`가 tool call name을 검증하고 state/store/runtime을 주입해 `_run_one()` 또는 `_arun_one()`을 실행한다.
6. 결과는 `ToolMessage` 또는 `Command`로 state에 반영되고 다음 노드가 실행된다.

## PRD 관찰점

- LangGraph는 툴 호출을 메시지 루프가 아니라 상태 전이와 노드 실행으로 표현한다.
- 툴은 결과를 돌려주는 것뿐 아니라 `Command`로 그래프 제어를 직접 변경할 수 있다.
- checkpointer와 interrupt는 Chapter 2의 memory/history, HITL gate를 런타임 수준 기능으로 확장한다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 런타임이 해주는 것

| 구분 | 개발자가 제공 | LangGraph가 생성/관리 |
| --- | --- | --- |
| Graph | `StateGraph`, node 함수, edge/conditional edge | `CompiledStateGraph`, Pregel execution, state propagation |
| Tool node | tools list, optional wrappers | `ToolNode` registry, state/store/runtime injection, parallel execution |
| Context/history | state schema, messages key, checkpointer/store 선택 | `StateSnapshot`, checkpoint, interrupt/resume |
| Tool result | tool function return 또는 `Command` | `ToolMessage`/`Command`를 state update로 반영 |

### 객체 포함 관계

- User graph builder
  - state schema
  - model node
  - `ToolNode(tools=[...])`
  - `tools_condition`
  - checkpointer/store option
- Runtime
  - `CompiledStateGraph`
  - `Pregel`
  - `ToolRuntime`
  - `ToolCallRequest`

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `ToolCall` | AIMessage/direct input -> `ToolNode` | `name`, `args`, `id`, `type` |
| `ToolRuntime` | graph runtime -> tool execution | `state`, `store`, `config`, context |
| `ToolCallRequest` | `ToolNode` -> wrapper/executor | `tool_call`, `tool`, `state`, `runtime` |
| `ToolMessage` | executor -> graph state | tool result text/artifact/status |
| `Command` | tool -> Pregel runtime | state update or routing instruction |

### 코드 스니펫

`compile()`이 사용자 graph definition을 runnable runtime으로 바꾼다.

```python
# frameworks/langgraph/libs/langgraph/langgraph/graph/state.py:1055
def compile(self, checkpointer: Checkpointer = None, *, cache=None, store=None,
            interrupt_before=None, interrupt_after=None, debug=False, name=None):
    """Compiles the StateGraph into a CompiledStateGraph object."""
```

`ToolNode`는 세 가지 input shape를 받는다. 즉 model message 루프뿐 아니라 직접 tool call 실행도 가능하다.

```python
# frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py:635
# 1. Graph state with messages
# 2. Message List: [AIMessage(..., tool_calls=[...])]
# 3. Direct Tool Calls: [{"name": "tool", "args": {...}, "id": "1"}]
```

tool 실행 직전에는 state/runtime이 붙은 request 객체가 만들어진다.

```python
# frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py:1012
tool = self.tools_by_name.get(call["name"])
tool_request = ToolCallRequest(
    tool_call=call, tool=tool, state=tool_runtime.state, runtime=tool_runtime,
)
```

### 입력에서 출력까지

1. 개발자는 state schema와 node/edge를 정의한다.
2. LangGraph는 `compile()`로 runnable graph를 만든다.
3. model node가 state의 messages를 보고 AIMessage를 만든다.
4. `tools_condition`이 tool_calls 존재 여부로 `ToolNode` 이동을 결정한다.
5. `ToolNode`가 tool call에 state/store/runtime을 주입해 실행한다.
6. `ToolMessage` 또는 `Command`가 graph state를 갱신하고 다음 node가 실행된다.

### Context management 관점

LangGraph에서 context는 “messages list” 하나가 아니라 graph state 전체다. 사용자는 state schema/checkpointer/store를 정하고, 런타임은 각 tool call에 필요한 state 조각과 persistent store를 주입한다.
