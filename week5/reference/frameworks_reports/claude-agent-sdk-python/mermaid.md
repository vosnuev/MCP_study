# Claude Agent SDK Python Mermaid

```mermaid
flowchart TD
    User["Python caller"] --> SDKClient["ClaudeSDKClient"]
    subgraph PythonSDK["Claude Agent SDK Python"]
        SDKClient --> Options["ClaudeAgentOptions"]
        Options --> Permission["Permission settings"]
        Options --> McpConfig["MCP server configs"]
        SdkMcp["SDK MCP server"] --> McpConfig
        SDKClient --> Transport["SubprocessCLITransport"]
        Transport --> StreamParser["Stream JSON parser"]
        StreamParser --> Messages["Assistant and tool blocks"]
        Permission --> Control["Control protocol"]
        SdkMcp --> Control
    end
    Transport --> ClaudeCode["Claude Code CLI runtime"]
    ClaudeCode --> LLM["Claude model"]
    ClaudeCode --> ExternalMcp["External or SDK MCP servers"]
    ClaudeCode --> StreamParser
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `ClaudeAgentOptions` | 개발자가 제공하는 options DTO다. |
| `SubprocessCLITransport` | SDK가 options를 CLI flags와 MCP config JSON으로 변환하는 경계다. |
| `Claude Code CLI runtime` | 실제 model loop와 tool loop를 보유한 host다. |
| `Control protocol` | permission request와 SDK MCP server request가 오가는 경로다. |

## 화살표의 DTO

- `Options -> Transport`: tools, allowed_tools, mcp_servers, permission_mode.
- `Transport -> ClaudeCode`: `--mcp-config`, `--allowedTools`, `--permission-mode` flags.
- `ClaudeCode -> StreamParser`: stream-json message blocks.

## 개발자와 SDK 경계

개발자는 Python options와 SDK MCP server를 제공한다. SDK는 transport와 stream parsing을 맡고, Claude Code CLI가 context/history/tool execution을 관리한다.
