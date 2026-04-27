# Google ADK Python Mermaid

```mermaid
flowchart TD
    User["User invocation"] --> Runner["Runner"]
    subgraph ADK["ADK LLM flow"]
        Runner --> Agent["LlmAgent"]
        Agent --> Tools["BaseTool list"]
        Agent --> Toolsets["BaseToolset list"]
        McpToolset["McpToolset"] --> Toolsets
        Toolsets --> McpTools["McpTool wrappers"]
        Tools --> LlmRequest["LlmRequest declarations"]
        McpTools --> LlmRequest
        LlmRequest --> LlmFlow["BaseLlmFlow"]
        LlmFlow --> Model["Model call"]
        Model --> FunctionCalls["Function calls"]
        FunctionCalls --> Handler["handle_function_calls_async"]
        Handler --> ToolContext["ToolContext"]
        ToolContext --> ToolRun["Tool run_async"]
        ToolRun --> Event["Function response Event"]
        Event --> LlmFlow
    end
    McpToolset --> ExternalMcp["External MCP servers"]
    Model --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `LlmAgent` | 개발자가 model/instruction/tools를 주입하는 객체다. |
| `LlmRequest declarations` | ADK가 tool declarations를 model request config에 넣은 결과다. |
| `ToolContext` | invocation/session/plugin context가 tool에 전달되는 wrapper다. |
| `Function response Event` | tool 결과가 다음 flow context로 들어가는 단위다. |

## 화살표의 DTO

- `McpToolset -> McpTool wrappers`: MCP `Tool` schema -> ADK `BaseTool`.
- `Model -> FunctionCalls`: `types.FunctionCall`.
- `ToolRun -> Event`: function response event.

## 개발자와 ADK 경계

개발자는 Agent와 tool/toolset을 선언한다. ADK는 `LlmRequest`, `ToolContext`, event stream, session state insertion을 관리한다.
