# LangGraph Mermaid

```mermaid
flowchart TD
    Builder["StateGraph builder"] --> Compiled["CompiledStateGraph"]
    subgraph Runtime["Pregel graph runtime"]
        Compiled --> Pregel["Pregel invoke or stream"]
        Pregel --> ModelNode["Model node"]
        ModelNode --> AIMessage["AIMessage.tool_calls"]
        AIMessage --> ToolsCondition["tools_condition"]
        ToolsCondition --> ToolNode["ToolNode"]
        ToolRegistry["Tool registry"] --> ToolNode
        StateStore["State and store"] --> ToolRuntime["ToolRuntime injection"]
        ToolRuntime --> ToolNode
        ToolNode --> ToolMessage["ToolMessage"]
        ToolNode --> Command["Command or interrupt"]
        ToolMessage --> State["Graph state"]
        Command --> State
        State --> Pregel
    end
    ModelNode --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `StateGraph builder` | 개발자가 node/edge/state schema를 선언하는 영역이다. |
| `Pregel graph runtime` | LangGraph가 compile 후 실행하는 내부 런타임이다. |
| `ToolRuntime injection` | state/store/config를 tool call에 붙이는 단계다. |
| `Command or interrupt` | tool result가 단순 text가 아니라 graph 제어 흐름을 바꿀 수 있는 DTO다. |

## 화살표의 DTO

- `AIMessage -> tools_condition`: `tool_calls` presence.
- `ToolRuntime -> ToolNode`: `ToolRuntime(state, store, config)`.
- `ToolNode -> State`: `ToolMessage` or `Command`.

## 개발자와 프레임워크 경계

개발자는 state shape와 routing을 정의한다. LangGraph는 checkpoint, interrupt, state propagation, tool execution injection을 수행한다.
