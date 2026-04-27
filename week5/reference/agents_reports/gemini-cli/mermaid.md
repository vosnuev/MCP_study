# Gemini CLI Mermaid

```mermaid
flowchart TD
    User["User prompt"] --> Turn["Turn"]
    subgraph GeminiCLI["Gemini CLI core"]
        McpManager["McpClientManager"] --> McpTools["DiscoveredMCPTool list"]
        Builtins["Built-in tools"] --> Registry["ToolRegistry"]
        CommandTools["Command discovered tools"] --> Registry
        McpTools --> Registry
        Registry --> Declarations["Function declarations"]
        Turn --> ChatStream["chat.sendMessageStream"]
        Declarations --> ChatStream
        ChatStream --> PendingCalls["Pending tool calls"]
        PendingCalls --> ToolEvent["ToolCallRequest event"]
        ToolEvent --> Invocation["ToolInvocation execution"]
        Registry --> Invocation
        Invocation --> ToolResult["ToolResult"]
        ToolResult --> Turn
    end
    McpManager --> ExternalMcp["External MCP servers"]
    ChatStream --> Gemini["Gemini model"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `McpClientManager` | MCP servers를 연결하고 tools를 발견한다. |
| `ToolRegistry` | builtin/command/MCP tools를 LLM-visible name으로 보관한다. |
| `Turn` | Gemini stream을 product event stream으로 바꾼다. |
| `ToolCallRequest event` | UI/runner가 실행해야 할 tool call DTO다. |

## 화살표의 DTO

- `Registry -> Declarations`: Gemini function declarations.
- `ChatStream -> PendingCalls`: Gemini `FunctionCall`.
- `PendingCalls -> ToolEvent`: `ToolCallRequestInfo(callId, name, args, prompt_id)`.

## 사용자와 런타임 경계

사용자는 prompt/settings/MCP config를 제공한다. Gemini CLI는 discovery, naming, event conversion, confirmation/execution handoff를 담당한다.
