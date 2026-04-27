# OpenAI Agents SDK Mermaid

```mermaid
flowchart TD
    User["User input"] --> Runner["Runner / AgentRunner"]
    subgraph SDK["OpenAI Agents SDK runtime"]
        Runner --> Agent["Agent"]
        Agent --> LocalTools["Local FunctionTool list"]
        Agent --> McpServers["MCPServer list"]
        McpServers --> McpUtil["MCP tool conversion"]
        LocalTools --> ToolSurface["Model-visible tools"]
        McpUtil --> ToolSurface
        Runner --> ModelAdapter["Model adapter"]
        ModelAdapter --> ModelResponse["ModelResponse with tool calls"]
        ModelResponse --> TurnResolution["Turn resolution"]
        TurnResolution --> ToolExecution["Tool execution and approval"]
        ToolSurface --> ToolExecution
        ToolExecution --> ToolOutput["Tool output items"]
        ToolOutput --> History["Run history"]
        History --> Runner
    end
    McpServers --> ExternalMcp["External MCP servers"]
    ModelAdapter --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Agent` | 개발자가 생성한다. `tools`, `mcp_servers`, `mcp_config`를 포함한다. |
| `ToolSurface` | SDK가 매 run마다 `Agent.get_all_tools()`로 만든 모델 노출 tool list다. |
| `TurnResolution`/`ToolExecution` | SDK 내부 영역이다. 모델 tool call을 `ToolRunFunction`으로 정리하고 approval/guardrail을 실행한다. |
| `History` | SDK가 관리하는 다음 model step 입력이다. tool output item이 여기로 들어간다. |

## 화살표의 DTO

- `Agent -> ToolSurface`: `list[Tool]` including local `FunctionTool` and MCP-derived tools.
- `ModelResponse -> TurnResolution`: model response items with function/tool call payloads.
- `ToolExecution -> ToolOutput`: `FunctionToolResult` plus guardrail results.

## 개발자와 SDK 경계

개발자는 tool callback과 MCP server lifecycle을 제공한다. SDK는 tool schema 병합, model request injection, tool call parsing, result injection을 처리한다.
