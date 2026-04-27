# PydanticAI Mermaid

```mermaid
flowchart TD
    User["User prompt"] --> Agent["Agent"]
    subgraph Runtime["PydanticAI runtime"]
        Agent --> CombinedToolset["Combined toolset"]
        FunctionTools["Function tools"] --> CombinedToolset
        UserToolsets["User and dynamic toolsets"] --> CombinedToolset
        MCPServer["MCPServer as Toolset"] --> CombinedToolset
        CombinedToolset --> ToolManager["ToolManager"]
        ToolManager --> ToolDefs["Tool definitions"]
        Agent --> Graph["Agent graph"]
        Graph --> ModelRequest["ModelRequest"]
        ToolDefs --> ModelRequest
        ModelRequest --> Model["Model adapter"]
        Model --> ModelResponse["ModelResponse ToolCallPart"]
        ModelResponse --> CallTools["_call_tools"]
        ToolManager --> CallTools
        CallTools --> ToolReturn["ToolReturnPart or RetryPromptPart"]
        ToolReturn --> ModelRequest
    end
    MCPServer --> ExternalMcp["External MCP servers"]
    Model --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Agent` | 개발자가 생성하며 model, instructions, deps, toolsets를 담는다. |
| `CombinedToolset` | 프레임워크가 함수 toolset, user toolset, MCP toolset을 합친 결과다. |
| `ToolManager` | 프레임워크 내부 validator/dispatcher/cache다. |
| `ToolReturnPart` | tool output이 다음 `ModelRequest`에 들어가는 DTO다. |

## 화살표의 DTO

- `ToolDefs -> ModelRequest`: `ToolDefinition` list.
- `ModelResponse -> CallTools`: `ToolCallPart` list.
- `CallTools -> ToolReturn`: `ToolReturnPart`, `RetryPromptPart`, deferred metadata.

## 개발자와 프레임워크 경계

개발자는 deps와 toolset을 제공한다. PydanticAI는 deps를 `RunContext`로 감싸고, tool call validation과 result part ordering을 관리한다.
