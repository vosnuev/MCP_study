# OpenCode Mermaid

```mermaid
flowchart TD
    User["User message"] --> Agent["Agent.Run"]
    subgraph OpenCode["OpenCode runtime"]
        Startup["cmd/root initMCPTools"] --> McpDiscovery["GetMcpTools"]
        McpDiscovery --> McpTools["mcpTool wrappers"]
        LocalTools["Local BaseTool list"] --> ToolList["Agent tools"]
        McpTools --> ToolList
        Agent --> Provider["Provider.StreamResponse"]
        ToolList --> Provider
        Provider --> AssistantMessage["Assistant message tool calls"]
        AssistantMessage --> Permission["Permission service"]
        Permission --> ToolDispatch["Tool lookup and Run"]
        ToolList --> ToolDispatch
        ToolDispatch --> ToolResult["Tool result message"]
        ToolResult --> Agent
    end
    McpDiscovery --> ExternalMcp["External MCP servers"]
    Provider --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Agent.Run` | session history와 provider stream을 연결하는 runtime loop다. |
| `Agent tools` | built-in tools와 MCP wrapper가 합쳐진 `[]BaseTool`이다. |
| `Permission service` | tool execution 직전 product policy gate다. |
| `Tool result message` | 다음 model call의 history로 들어가는 result DTO다. |

## 화살표의 DTO

- `ToolList -> Provider`: tool info/schema.
- `AssistantMessage -> Permission`: `message.ToolCall(ID, Name, Input)`.
- `ToolDispatch -> ToolResult`: `message.ToolResult(ToolCallID, Content, IsError)`.

## 사용자와 런타임 경계

사용자는 MCP/provider config를 둔다. OpenCode는 startup discovery, provider streaming, tool lookup, permission, message persistence를 처리한다.
