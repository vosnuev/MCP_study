# Hermes Agent Mermaid

```mermaid
flowchart TD
    User["CLI user"] --> HermesCLI["HermesCLI loop"]
    subgraph Hermes["Hermes Agent runtime"]
        BuiltinImports["Built-in tool imports"] --> Registry["ToolRegistry"]
        McpDiscovery["discover_mcp_tools"] --> Registry
        Registry --> ToolDefs["get_tool_definitions"]
        ToolDefs --> ChatRequest["Chat completions request"]
        ChatRequest --> Assistant["Assistant tool_calls"]
        Assistant --> Handler["handle_function_call"]
        Handler --> RegistryDispatch["registry.dispatch"]
        Registry --> RegistryDispatch
        RegistryDispatch --> ToolResult["Tool result message"]
        ToolResult --> HermesCLI
        ConfigWatcher["MCP config watcher"] --> McpDiscovery
    end
    McpDiscovery --> ExternalMcp["External MCP servers"]
    ChatRequest --> LLM["OpenAI-compatible model"]
    HermesServe["Hermes MCP server"] --> ExternalHosts["External MCP hosts"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `ToolRegistry` | built-in/plugin/MCP tools의 schema와 handler를 보관한다. |
| `get_tool_definitions` | registry entries를 OpenAI-compatible tools array로 만든다. |
| `handle_function_call` | model `tool_calls`를 args coercion과 hook 이후 registry dispatch로 넘긴다. |
| `Config watcher` | MCP server config 변경 시 registry/tool surface를 갱신한다. |

## 화살표의 DTO

- `Registry -> ToolDefs`: OpenAI function tool definition dicts.
- `Assistant -> Handler`: tool call id, function name, JSON arguments.
- `RegistryDispatch -> ToolResult`: JSON/string result for tool role message.

## 사용자와 런타임 경계

사용자는 prompt, enabled toolsets, config.yaml을 제공한다. Hermes는 tool registry discovery, OpenAI tools payload, dispatch hooks, history append를 처리한다.
