# Codex Mermaid

```mermaid
flowchart TD
    User["User submit"] --> Thread["CodexThread"]
    subgraph CodexRuntime["Codex Rust runtime"]
        Thread --> Session["ModelClientSession"]
        Session --> Prompt["Prompt and history"]
        Session --> ToolPlan["Tool registry plan"]
        LocalTools["Local tools"] --> ToolPlan
        DynamicTools["Dynamic and agent job tools"] --> ToolPlan
        McpManager["McpConnectionManager"] --> ToolPlan
        ToolPlan --> ResponsesTools["Responses API tools JSON"]
        Prompt --> ModelRequest["Model request"]
        ResponsesTools --> ModelRequest
        ModelRequest --> ModelStream["Model stream"]
        ModelStream --> Dispatcher["Tool call dispatcher"]
        Dispatcher --> LocalExec["Local execution"]
        Dispatcher --> McpCall["MCP call"]
        McpManager --> McpCall
        LocalExec --> ResultItems["Result input items"]
        McpCall --> ResultItems
        ResultItems --> Session
    end
    McpManager --> ExternalMcp["External MCP servers"]
    ModelRequest --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `CodexThread` | UI/CLI에서 들어온 op를 Codex session에 넘기는 thread boundary다. |
| `ModelClientSession` | 한 turn의 prompt, tools, model stream을 관리한다. |
| `Tool registry plan` | local/dynamic/MCP tools를 Responses API JSON으로 만드는 단계다. |
| `McpConnectionManager` | MCP server discovery/cache/call_tool을 담당한다. |

## 화살표의 DTO

- `Prompt -> ModelRequest`: instructions, formatted input/history.
- `ToolPlan -> ResponsesTools`: Responses API `tools` JSON.
- `Dispatcher -> McpCall`: server name, tool name, JSON arguments, meta.

## 사용자와 런타임 경계

사용자는 prompt/config/approval을 제공한다. Codex는 prompt assembly, tool JSON creation, stream parsing, result item insertion을 관리한다.
