# Cline Mermaid

```mermaid
flowchart TD
    User["User task"] --> Task["Task loop"]
    subgraph ClineRuntime["Cline VS Code extension"]
        Task --> ApiHandler["ApiHandler stream"]
        ApiHandler --> AssistantText["Assistant text stream"]
        AssistantText --> Parser["parseAssistantMessageV2"]
        Parser --> ToolBlocks["ToolUse blocks"]
        ToolBlocks --> Executor["ToolExecutor"]
        Executor --> Coordinator["ToolExecutorCoordinator"]
        Coordinator --> McpToolHandler["UseMcpToolHandler"]
        Coordinator --> ResourceHandler["AccessMcpResourceHandler"]
        McpHub["McpHub"] --> McpToolHandler
        McpHub --> ResourceHandler
        McpToolHandler --> Approval["Auto or user approval"]
        Approval --> ToolResult["Tool result content"]
        ToolResult --> Task
    end
    McpHub --> ExternalMcp["External MCP servers"]
    ApiHandler --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Task loop` | Cline의 recursive model/tool execution loop다. |
| `parseAssistantMessageV2` | assistant text를 structured `ToolUse` block으로 바꾼다. |
| `McpHub` | MCP server connection/tools/resources 상태를 가진 hub다. |
| `Tool result content` | 다음 model request에 user feedback 형태로 들어간다. |

## 화살표의 DTO

- `Parser -> ToolBlocks`: `ToolUse(name, params)`.
- `McpToolHandler -> Approval`: `ClineAskUseMcpServer` JSON.
- `McpHub -> ToolResult`: MCP call result text/content.

## 사용자와 런타임 경계

사용자는 approval을 결정하고 workspace prompt를 제공한다. Cline은 context collection, block parsing, approval UI, MCP hub dispatch를 처리한다.
