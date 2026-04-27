# LangChain Mermaid

```mermaid
flowchart TD
    User["User messages"] --> AgentFactory["create_agent"]
    subgraph LangChain["LangChain v1 agent"]
        AgentFactory --> StateGraph["StateGraph"]
        StateGraph --> ModelNode["Model node"]
        StateGraph --> ToolNode["ToolNode"]
        Tools["BaseTool and StructuredTool list"] --> ToolNode
        Tools --> ModelNode
        ModelNode --> AIMessage["AIMessage.tool_calls"]
        AIMessage --> Condition["tools_condition"]
        Condition --> ToolNode
        ToolNode --> ToolMessage["ToolMessage"]
        ToolMessage --> MessagesState["Messages state"]
        MessagesState --> ModelNode
    end
    ModelNode --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `create_agent` | 개발자가 호출하는 factory다. |
| `StateGraph` | LangChain이 구성하는 LangGraph graph다. |
| `BaseTool and StructuredTool list` | 개발자 함수 또는 tool class가 schema와 실행 가능 객체로 변환된 표면이다. |
| `Messages state` | context/history 역할을 하는 state다. |

## 화살표의 DTO

- `AIMessage -> Condition`: `AIMessage.tool_calls`.
- `ToolNode -> ToolMessage`: `ToolMessage(content, tool_call_id)`.
- `MessagesState -> ModelNode`: updated message list.

## 개발자와 프레임워크 경계

개발자는 model/tools/messages를 넣는다. LangChain은 graph loop, provider별 tool call normalization, `ToolMessage` injection을 처리한다.
