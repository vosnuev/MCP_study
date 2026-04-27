# OpenHands Mermaid

```mermaid
flowchart TD
    User["User task"] --> EventStream["EventStream"]
    subgraph OpenHands["OpenHands runtime"]
        Config["MCP config"] --> Clients["MCPClient list"]
        Clients --> ToolSchemas["MCP tools as schemas"]
        EventStream --> LLM["LLM completion"]
        ToolSchemas --> LLM
        LLM --> Message["Message.tool_calls"]
        Message --> McpAction["MCPAction call_tool_mcp"]
        McpAction --> Utils["call_tool_mcp dispatcher"]
        Clients --> Utils
        Utils --> Observation["MCPObservation"]
        Observation --> EventStream
    end
    Clients --> ExternalMcp["External MCP servers"]
    LLM --> Model["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `EventStream` | OpenHands의 action/observation context 저장소다. |
| `MCPClient list` | config에서 만들어진 MCP server clients다. |
| `MCPAction` | 모델 tool call이 runtime action으로 변환된 DTO다. |
| `MCPObservation` | MCP result가 event stream에 들어가는 DTO다. |

## 화살표의 DTO

- `Clients -> ToolSchemas`: ChatCompletion tool parameter dicts.
- `Message -> McpAction`: `name`, `arguments`.
- `Utils -> Observation`: JSON serialized MCP response.

## 사용자와 런타임 경계

사용자는 task와 MCP config를 제공한다. OpenHands는 tool schema conversion, action dispatch, observation-based context injection을 관리한다.
