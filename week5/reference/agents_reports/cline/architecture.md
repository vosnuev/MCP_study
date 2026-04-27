# Cline Architecture

## PRD 연결점

Cline은 VS Code extension task loop에서 모델 stream을 XML-like assistant blocks로 파싱하고, `ToolExecutor`와 handler들이 각 block을 실행한다. MCP는 `use_mcp_tool`/`access_mcp_resource` handler가 `McpHub`에 위임하는 product-level tool surface다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Task loop | `agents/cline/src/core/task/index.ts:154`, `:210`, `:213`, `:302`, `:469`, `:543`, `:1840`, `:1842`, `:2187`, `:2329`, `:2922`, `:3197`, `:3325` |
| Assistant parser | `agents/cline/src/core/assistant-message/parse-assistant-message.ts:28` |
| ToolExecutor | `agents/cline/src/core/task/ToolExecutor.ts:63`, `:67`, `:155`, `:310`, `:573` |
| Tool coordinator | `agents/cline/src/core/task/tools/ToolExecutorCoordinator.ts:36`, `:52`, `:62`, `:162` |
| McpHub | `agents/cline/src/services/mcp/McpHub.ts:51` |
| MCP tool handler | `agents/cline/src/core/task/tools/handlers/UseMcpToolHandler.ts:14`, `:46`, `:89`, `:118`, `:168` |
| MCP resource handler | `agents/cline/src/core/task/tools/handlers/AccessMcpResourceHandler.ts:45`, `:103`, `:145` |
| Approval utility | `agents/cline/src/core/task/tools/utils/ToolResultUtils.ts:125` |
| Command handler policy | `agents/cline/src/core/task/tools/handlers/ExecuteCommandToolHandler.ts:90`, `:161`, `:250`, `:280` |

## 런타임 객체 모델

- `Task`는 API handler, `McpHub`, conversation state, UI presentation scheduler를 가진다.
- `parseAssistantMessageV2()`는 assistant text stream을 `ToolUse` block들로 변환한다.
- `ToolExecutor`는 block과 runtime config를 받아 handler coordinator로 넘긴다.
- `UseMcpToolHandler`와 `AccessMcpResourceHandler`는 MCP-specific tool block을 처리한다.
- `McpHub`는 MCP server connections, tools/resources, approval metadata를 보유한다.

## 툴/MCP 호출 시퀀스

1. `Task.recursivelyMakeClineRequests()`가 모델 API 요청을 보내고 assistant stream을 누적한다.
2. `parseAssistantMessageV2()`가 assistant content를 tool use block으로 파싱한다.
3. `presentAssistantMessage()`가 block을 `ToolExecutor.execute()`에 넘긴다.
4. coordinator가 block type에 맞는 handler를 선택한다.
5. `UseMcpToolHandler`는 auto-approval 상태를 확인하고 필요 시 user approval을 요청한다.
6. 승인 후 `mcpHub.callTool(server_name, tool_name, parsedArguments, ulid)`을 호출하고 tool result를 user message content에 넣어 다음 recursive request로 이어간다.

## PRD 관찰점

- Cline은 provider-native tool call보다 assistant message block parsing이 중심이다.
- MCP는 일반 tool handler 중 하나로 노출되며, hub가 connection/resource/tool 상태를 통합 관리한다.
- UI approval과 tool result injection이 VS Code task loop 안에 강하게 결합되어 있다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 Cline이 해주는 것

| 구분 | 사용자가 제공 | Cline 런타임이 생성/관리 |
| --- | --- | --- |
| Task | user prompt, VS Code workspace, mode/settings | `Task`, `ContextManager`, `ApiHandler`, recursive request loop |
| Tool blocks | model output text/XML-like blocks | `parseAssistantMessageV2()`, `ToolUse` blocks |
| MCP | MCP server config managed by extension | `McpHub`, connection list, auto-approve metadata |
| Approval/result | user approval decision | ask/say UI messages, `ToolResponse`, `userMessageContent` |

### 객체 포함 관계

- `Task`
  - `mcpHub`
  - `api`
  - `terminalManager`
  - `contextManager`
  - task state with assistant/user message content
- `ToolExecutor`
  - `ToolExecutorCoordinator`
  - handler per tool block
- `UseMcpToolHandler`
  - `TaskConfig`
  - `mcpHub.callTool()`

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `ToolUse` | parser -> handler | `name`, `params`, `isNativeToolCall` |
| `block.params` for MCP | model output -> `UseMcpToolHandler` | `server_name`, `tool_name`, `arguments` JSON string |
| `ClineAskUseMcpServer` | handler -> approval UI | type, serverName, toolName, arguments |
| `ToolResponse` | handler -> task loop | result text/error/denied state |
| `userMessageContent` | task loop -> next model request | accumulated tool results and user feedback |

### 코드 스니펫

Task는 MCP hub와 API handler를 핵심 dependency로 가진다.

```ts
// agents/cline/src/core/task/index.ts:208
private controller: Controller
private mcpHub: McpHub
api: ApiHandler
contextManager: ContextManager
```

streaming assistant text는 매 chunk마다 tool/content block으로 다시 파싱된다.

```ts
// agents/cline/src/core/task/index.ts:2919
const prevLength = this.taskState.assistantMessageContent.length
this.taskState.assistantMessageContent = parseAssistantMessageV2(assistantMessage)
```

MCP tool block은 params JSON을 파싱하고 approval 후 hub에 위임한다.

```ts
// agents/cline/src/core/task/tools/handlers/UseMcpToolHandler.ts:46
const server_name = block.params.server_name
const tool_name = block.params.tool_name
const mcp_arguments = block.params.arguments
parsedArguments = JSON.parse(mcp_arguments)
const toolResult = await config.services.mcpHub.callTool(server_name, tool_name, parsedArguments, config.ulid)
```

### 입력에서 출력까지

1. 사용자가 Cline task를 시작한다.
2. Task가 workspace/context를 모아 model API stream을 요청한다.
3. assistant text가 누적되고 `parseAssistantMessageV2()`가 `ToolUse` block을 만든다.
4. `ToolExecutor`가 block name에 맞는 handler를 선택한다.
5. MCP handler는 approval UI를 거친 뒤 `McpHub.callTool()`을 호출한다.
6. tool response는 `userMessageContent`에 들어가 recursive request의 다음 model context가 된다.

### Context management 관점

Cline의 context는 VS Code workspace context, task transcript, tool feedback UI가 합쳐진다. 개발자가 직접 코드를 호출하는 framework는 아니지만, 제품 런타임이 context collection과 result injection을 강하게 통제한다.
