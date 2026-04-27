# OpenCode Architecture

## PRD 연결점

OpenCode는 Go service 구조에서 `Agent`가 provider와 `tools.BaseTool` 목록을 가지고 stream 응답을 반복 처리한다. MCP는 startup 때 discovered `mcpTool` wrapper로 `BaseTool` 목록에 합류한다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| root 초기화 | `agents/opencode/cmd/root.go:108`, `:195`, `:204`, `:256` |
| Session service | `agents/opencode/internal/session/session.go:12`, `:26`, `:41`, `:54` |
| Permission service | `agents/opencode/internal/permission/permission.go:16`, `:25`, `:36`, `:74`, `:110` |
| Agent loop | `agents/opencode/internal/llm/agent/agent.go:29`, `:37`, `:48`, `:64`, `:73`, `:198`, `:324`, `:350`, `:367`, `:390`, `:445`, `:461`, `:473`, `:483`, `:706`, `:749` |
| Provider interface | `agents/opencode/internal/llm/provider/provider.go:37`, `:44`, `:53`, `:76`, `:86`, `:181`, `:190` |
| Tool interface | `agents/opencode/internal/llm/tools/tools.go:8`, `:30`, `:63`, `:69` |
| MCP tools | `agents/opencode/internal/llm/agent/mcp-tools.go:25`, `:48`, `:86`, `:107`, `:117`, `:131`, `:140`, `:142`, `:169`, `:176`, `:188` |

## 런타임 객체 모델

- `Agent`는 provider, tools, session/message state, event channel을 가진다.
- `Provider`는 `StreamResponse(ctx, msgHistory, tools)`로 모델별 tool schema 변환과 streaming을 추상화한다.
- `tools.BaseTool`은 `Info()`와 `Run()`만 가진 단순한 product-level tool interface다.
- `mcpTool`은 MCP client와 tool metadata를 감싼 `BaseTool` 구현체다.
- `permission.Service`는 tool 실행 전에 사용자 승인 요청/auto-approve를 처리한다.

## 툴/MCP 호출 시퀀스

1. `cmd/root.go`에서 앱 시작 시 `initMCPTools()`가 `GetMcpTools()`를 호출한다.
2. config의 MCP server마다 stdio 또는 SSE client를 만들고 `list_tools` 결과를 `mcpTool`로 감싼다.
3. `NewAgent()`가 provider와 tool 목록을 가진 agent를 만든다.
4. `Agent.Run()`이 `provider.StreamResponse(ctx, msgHistory, a.tools)`로 모델 stream을 연다.
5. assistant message의 tool calls를 순회하며 이름으로 tool을 찾고 permission을 확인한다.
6. `tool.Run()`이 로컬 또는 MCP client `call_tool`을 실행하고, tool result message를 히스토리에 추가한다.

## PRD 관찰점

- OpenCode의 MCP integration은 startup discovery 후 `BaseTool` 목록에 정착하는 방식이다.
- provider마다 schema/tool-call parsing은 다르지만 agent loop는 `BaseTool` interface에 의존한다.
- permission service가 product 정책 gate로 agent와 tool implementation 사이에 있다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 OpenCode가 해주는 것

| 구분 | 사용자가 제공 | OpenCode 런타임이 생성/관리 |
| --- | --- | --- |
| Agent config | agent name, provider config, MCP server config | `agent` service, provider instances, title/summarize providers |
| Tool | built-in tool implementations, MCP config | `[]tools.BaseTool`, `mcpTool` wrappers |
| Context/history | session id, message history | message service persistence, assistant/tool result messages |
| Permission | policy/permission service | approval request, auto-approve, denied errors |

### 객체 포함 관계

- `agent`
  - `sessions` service
  - `messages` service
  - `tools []BaseTool`
  - `provider Provider`
- `mcpTool`
  - MCP client
  - permission service
  - tool metadata

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `tools.ToolInfo` | tool -> provider/model schema | name, description, input schema |
| `message.ToolCall` | assistant message -> agent loop | ID, Name, Input |
| `tools.ToolCall` | agent loop -> `BaseTool.Run()` | ID, Name, Input |
| `message.ToolResult` | tool -> message history | ToolCallID, Content, IsError |
| MCP config | config -> `GetMcpTools()` | type, command/url, env/args/headers |

### 코드 스니펫

Agent service는 provider와 tool list를 포함한다.

```go
// agents/opencode/internal/llm/agent/agent.go:60
type agent struct {
    sessions session.Service
    messages message.Service
    tools    []tools.BaseTool
    provider provider.Provider
}
```

모델 stream 후 assistant message에 쌓인 tool call을 실행한다.

```go
// agents/opencode/internal/llm/agent/agent.go:350
toolCalls := assistantMsg.ToolCalls()
for i, toolCall := range toolCalls {
    var tool tools.BaseTool
    for _, availableTool := range a.tools {
        if availableTool.Info().Name == toolCall.Name { tool = availableTool; break }
    }
    toolResult, toolErr := tool.Run(ctx, tools.ToolCall{ID: toolCall.ID, Name: toolCall.Name, Input: toolCall.Input})
}
```

MCP servers는 startup 시 `BaseTool` wrapper로 변환된다.

```go
// agents/opencode/internal/llm/agent/mcp-tools.go:169
func GetMcpTools(ctx context.Context, permissions permission.Service) []tools.BaseTool {
    for name, m := range config.Get().MCPServers {
        c, err := client.NewStdioMCPClient(m.Command, m.Env, m.Args...)
        mcpTools = append(mcpTools, getTools(ctx, name, m, permissions, c)...)
    }
    return mcpTools
}
```

### 입력에서 출력까지

1. OpenCode가 config에서 provider와 MCP server 목록을 읽는다.
2. MCP tools는 `BaseTool` 구현체로 wrapping되어 agent tool list에 들어간다.
3. provider가 message history와 tool list를 받아 model stream을 만든다.
4. stream parser가 assistant message에 tool calls를 붙인다.
5. agent loop가 tool name으로 `BaseTool`을 찾아 `Run()`을 호출한다.
6. tool result message가 저장되고 다음 loop에서 모델 context로 사용된다.

### Context management 관점

OpenCode에서 context는 `message.Service`의 session history가 중심이다. 개발자/사용자는 provider와 MCP config를 제공하고, 런타임은 assistant/tool messages를 session에 저장해 다음 model call에 넘긴다.
