# Goose Mermaid

```mermaid
flowchart TD
    User["User message"] --> Agent["Goose Agent"]
    subgraph GooseRuntime["Goose runtime"]
        Agent --> Provider["SharedProvider.complete"]
        Agent --> ExtensionManager["ExtensionManager"]
        ExtensionManager --> PrefixedTools["Prefixed tool list"]
        PrefixedTools --> Provider
        Provider --> ToolRequests["ToolRequest messages"]
        ToolRequests --> Approval["Approval handling"]
        Approval --> Dispatch["Extension dispatch"]
        ExtensionManager --> Dispatch
        Dispatch --> ToolResponses["ToolResponse messages"]
        ToolResponses --> Conversation["Conversation history"]
        Conversation --> Agent
    end
    ExtensionManager --> McpClients["MCP clients"]
    McpClients --> ExternalMcp["External extensions or MCP servers"]
    Provider --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Goose Agent` | provider, session, extension manager를 가진 중심 객체다. |
| `ExtensionManager` | MCP-like extensions의 tool/resource/prompt namespace를 관리한다. |
| `Approval handling` | tool confirmation router와 user decision이 위치하는 곳이다. |
| `Conversation history` | ToolRequest/ToolResponse가 저장되는 context다. |

## 화살표의 DTO

- `PrefixedTools -> Provider`: provider-visible tool list.
- `Provider -> ToolRequests`: `ToolRequest` message content.
- `Dispatch -> ToolResponses`: `ToolResponse` content.

## 사용자와 런타임 경계

사용자는 extension config와 session input을 제공한다. Goose는 prefixing, approval, MCP dispatch, response reinjection을 담당한다.
