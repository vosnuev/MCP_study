# CrewAI Mermaid

```mermaid
flowchart TD
    User["Kickoff"] --> Crew["Crew"]
    subgraph CrewAIRuntime["CrewAI runtime"]
        Crew --> Task["Task"]
        Task --> Agent["Agent"]
        Agent --> Executor["CrewAgentExecutor"]
        Agent --> AgentTools["Agent tools"]
        Agent --> McpConfigs["Agent mcps"]
        McpConfigs --> Resolver["MCPToolResolver"]
        Resolver --> McpNativeTool["MCPNativeTool"]
        AgentTools --> ToolSurface["Executor tool surface"]
        McpNativeTool --> ToolSurface
        Executor --> LlmCall["LLM call"]
        LlmCall --> ToolCall["Native tool call or ReAct action"]
        ToolCall --> ToolUsage["ToolUsage"]
        ToolSurface --> ToolUsage
        ToolUsage --> Observation["Tool result observation"]
        Observation --> Executor
    end
    McpNativeTool --> ExternalMcp["External MCP servers"]
    LlmCall --> LLM["External LLM"]
```

<!-- mermaid-detail-v2 -->
## 다이어그램 읽는 법

| 노드 | 소유/역할 |
| --- | --- |
| `Crew`/`Task`/`Agent` | 개발자가 선언하는 high-level orchestration 객체다. |
| `CrewAgentExecutor` | CrewAI가 task 실행 시 만드는 model/tool loop다. |
| `MCPToolResolver` | Agent의 `mcps` 설정을 `BaseTool` 표면으로 변환한다. |
| `ToolUsage` | cache, usage tracking, actual tool call을 감싼 실행 레이어다. |

## 화살표의 DTO

- `Agent mcps -> MCPNativeTool`: MCP server ref and tool schema.
- `LlmCall -> ToolCall`: native function call or ReAct action text.
- `ToolUsage -> Observation`: tool result observation string/message.

## 개발자와 CrewAI 경계

개발자는 crew/task/agent/tools/mcps를 선언한다. CrewAI는 executor 생성, prompt assembly, native/ReAct loop, observation reinjection을 담당한다.
