# AutoGen Mermaid

```mermaid
flowchart TD
    User["User messages"] --> Assistant["AssistantAgent"]
    subgraph AutoGen["AutoGen runtime"]
        Assistant --> Workbenches["Workbench list"]
        StaticTools["FunctionTool list"] --> Workbenches
        McpWorkbench["McpWorkbench"] --> Workbenches
        Workbenches --> ToolSchemas["Tool schemas"]
        ToolSchemas --> ModelClient["ChatCompletionClient"]
        ModelClient --> FunctionCalls["FunctionCall list"]
        FunctionCalls --> RequestEvent["ToolCallRequestEvent"]
        RequestEvent --> Execute["_execute_tool_call"]
        Workbenches --> Execute
        Execute --> ExecutionEvent["ToolCallExecutionEvent"]
        ExecutionEvent --> Reflection["Reflection or summary"]
        Reflection --> Assistant
    end
    McpWorkbench --> ExternalMcp["External MCP servers"]
    ModelClient --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `AssistantAgent` | 개발자가 구성하는 agent shell이다. |
| `Workbench list` | tool registry에 해당한다. 로컬 tool과 MCP workbench가 같은 interface를 쓴다. |
| `ToolCallRequestEvent` | tool call 실행 전 관찰 가능한 event DTO다. |
| `ToolCallExecutionEvent` | 실행 결과 event DTO다. |

## 화살표의 DTO

- `Workbenches -> ToolSchemas`: `ToolSchema(name, description, parameters)`.
- `ModelClient -> FunctionCalls`: `FunctionCall` list.
- `Execute -> ExecutionEvent`: `FunctionExecutionResult`.

## 개발자와 AutoGen 경계

개발자는 model client, tools/workbench, model_context를 제공한다. AutoGen은 event stream, workbench lookup, parallel tool execution, reflection/summary를 담당한다.
