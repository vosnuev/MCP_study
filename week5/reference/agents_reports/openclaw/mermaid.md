# OpenClaw Mermaid

```mermaid
flowchart TD
    User["Channel or CLI input"] --> Runner["runEmbeddedPiAgent"]
    subgraph HostPath["OpenClaw embedded agent host path"]
        Runner --> Attempt["Embedded run attempt"]
        Attempt --> CoreTools["Core AnyAgentTool list"]
        Attempt --> BundleRuntime["SessionMcpRuntime"]
        BundleRuntime --> Catalog["MCP tool catalog"]
        Catalog --> Materializer["materializeBundleMcpToolsForRun"]
        Materializer --> McpAgentTools["MCP AnyAgentTool wrappers"]
        CoreTools --> ToolSurface["Model-visible tools"]
        McpAgentTools --> ToolSurface
        ToolSurface --> ModelStream["Model stream"]
        ModelStream --> ToolCall["Client tool call"]
        ToolCall --> ToolExecute["AnyAgentTool.execute"]
        ToolExecute --> Transcript["Tool result transcript"]
        Transcript --> Attempt
    end
    BundleRuntime --> ExternalMcp["External MCP servers"]
    ModelStream --> LLM["External LLM"]
    subgraph ServerPath["OpenClaw MCP server path"]
        OpenClawTools["OpenClaw tools and channel bridge"] --> ToolsMcpServer["Tools MCP server"]
        Gateway["Gateway client"] --> ChannelBridge["OpenClawChannelBridge"]
        ChannelBridge --> ChannelTools["Channel MCP tools"]
        ChannelTools --> ToolsMcpServer
    end
    ToolsMcpServer --> ExternalHosts["External MCP hosts"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `runEmbeddedPiAgent` | session/workspace/model/auth/failover를 준비하는 product runner다. |
| `SessionMcpRuntime` | session-scoped MCP clients와 catalog를 관리한다. |
| `materializeBundleMcpToolsForRun` | MCP catalog를 `AnyAgentTool` wrapper로 바꾼다. |
| `Tools MCP server` | 반대로 OpenClaw tools/channel bridge를 external MCP host에 노출한다. |

## 화살표의 DTO

- `Catalog -> Materializer`: `McpToolCatalog` with server/tool/inputSchema.
- `Materializer -> McpAgentTools`: `AnyAgentTool(name, description, parameters, execute)`.
- `ToolExecute -> Transcript`: `AgentToolResult` converted from MCP `CallToolResult`.

## 사용자와 런타임 경계

사용자는 prompt/config/allowlist를 제공한다. OpenClaw는 MCP lifecycle, safe naming, tool execution wrapper, transcript reinjection, MCP server export를 담당한다.
