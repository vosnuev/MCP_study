# Gemini CLI Architecture

## PRD 연결점

Gemini CLI는 `Turn`이 Gemini streaming response를 받아 `ToolCallRequest` event를 내보내고, `ToolRegistry`가 builtin/command/MCP discovered tools를 관리한다. MCP discovery는 `McpClientManager`가 담당하며 tool name은 provider-safe qualified name으로 변환된다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Turn stream | `agents/gemini-cli/packages/core/src/core/turn.ts:238`, `:263`, `:326`, `:423`, `:426` |
| Tool model | `agents/gemini-cli/packages/core/src/tools/tools.ts:47`, `:149`, `:157`, `:292`, `:390`, `:742`, `:1034` |
| ToolRegistry | `agents/gemini-cli/packages/core/src/tools/tool-registry.ts:21`, `:168`, `:231`, `:294`, `:338`, `:352`, `:681`, `:719`, `:735`, `:773` |
| MCP manager | `agents/gemini-cli/packages/core/src/tools/mcp-client-manager.ts:37`, `:40`, `:206`, `:235`, `:376`, `:528`, `:563`, `:619`, `:658`, `:687`, `:717` |
| MCP client | `agents/gemini-cli/packages/core/src/tools/mcp-client.ts:1775`, `:1851`, `:2167`, `:2244`, `:2357` |
| MCP tool naming | `agents/gemini-cli/packages/core/src/tools/mcp-tool.ts:30`, `:35`, `:42`, `:46`, `:60`, `:74` |

## 런타임 객체 모델

- `Turn`은 `chat.sendMessageStream`을 열고 Gemini event를 product event로 변환한다.
- `BaseToolInvocation`/`ToolInvocation`은 tool args, validation, confirmation, execution 결과를 표현한다.
- `ToolRegistry`는 builtin tools, discovered command tools, `DiscoveredMCPTool`을 한 목록으로 관리한다.
- `McpClientManager`는 MCP server config, client connection, discovery, refresh, stop/restart를 담당한다.
- MCP tool은 `mcp_` prefix와 qualified name separator로 provider-safe function name을 만든다.

## 툴/MCP 호출 시퀀스

1. startup 또는 refresh 단계에서 `McpClientManager.discoverAllMcpTools()`가 configured/extension MCP servers를 연결하고 tools를 발견한다.
2. `ToolRegistry`가 builtin tools와 MCP tools를 등록하고 Gemini function declarations를 생성한다.
3. `Turn`이 `chat.sendMessageStream`으로 모델 호출을 시작한다.
4. stream 중 function call이 나오면 `pendingToolCalls`에 쌓고 `GeminiEventType.ToolCallRequest`를 yield한다.
5. 상위 loop가 registry에서 tool invocation을 찾아 confirmation/approval을 처리한 뒤 실행한다.
6. tool result는 다음 turn input 또는 continuing stream context에 반영된다.

## PRD 관찰점

- Gemini CLI는 model turn과 tool execution을 event boundary로 분리한다.
- MCP tool naming normalization이 product integration의 중요한 계층이다.
- registry가 builtin, command-discovered, MCP tools를 모두 합쳐 model declarations를 만든다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 Gemini CLI가 해주는 것

| 구분 | 사용자가 제공 | Gemini CLI 런타임이 생성/관리 |
| --- | --- | --- |
| Turn input | prompt parts, model config key, abort signal | `Turn`, response stream, event yield |
| Tool registry | settings/MCP config, command tools, built-ins | `ToolRegistry`, declarations, active tool filtering |
| MCP | configured MCP servers/extensions | `McpClientManager`, connection/discovery/refresh |
| Tool call result | user approval/confirmation when needed | `ToolCallRequestInfo`, `ToolInvocation`, result return |

### 객체 포함 관계

- `Turn`
  - `GeminiChat`
  - prompt id
  - `pendingToolCalls`
- `ToolRegistry`
  - `allKnownTools`
  - config/message bus
  - builtin/discovered/MCP tools
- `McpClientManager`
  - MCP server configs
  - clients
  - discovery state

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| function declaration | `ToolRegistry` -> Gemini API | name, description, parameters |
| `FunctionCall` | Gemini response -> `Turn.handlePendingFunctionCall()` | name, args, id |
| `ToolCallRequestInfo` | Turn -> upper loop/UI | callId, name, args, prompt_id, traceId |
| `ToolInvocation` | registry -> executor | validation, confirmation, execute |
| `ToolResult` | executor -> next turn/chat | content, display, error metadata |

### 코드 스니펫

Turn은 Gemini chat stream을 product event stream으로 바꾼다.

```ts
// agents/gemini-cli/packages/core/src/core/turn.ts:238
export class Turn {
  readonly pendingToolCalls: ToolCallRequestInfo[] = [];
  constructor(private readonly chat: GeminiChat, private readonly prompt_id: string) {}
  async *run(modelConfigKey: ModelConfigKey, req: PartListUnion, signal: AbortSignal) { ... }
}
```

모델 function call은 `ToolCallRequestInfo`로 정규화된다.

```ts
// agents/gemini-cli/packages/core/src/core/turn.ts:406
const toolCallRequest: ToolCallRequestInfo = {
  callId, name, args, isClientInitiated: false, prompt_id: this.prompt_id, traceId,
};
this.pendingToolCalls.push(toolCallRequest);
return { type: GeminiEventType.ToolCallRequest, value: toolCallRequest };
```

Registry는 LLM이 보는 tool name으로 모든 tool을 보관한다.

```ts
// agents/gemini-cli/packages/core/src/tools/tool-registry.ts:231
export class ToolRegistry {
  private allKnownTools: Map<string, AnyDeclarativeTool> = new Map();
  constructor(config: Config, messageBus: MessageBus, isMainRegistry = false) { ... }
}
```

### 입력에서 출력까지

1. MCP manager가 settings의 MCP servers를 연결하고 tools를 registry에 등록한다.
2. ToolRegistry가 active tools를 Gemini function declarations로 만든다.
3. Turn이 prompt parts와 declarations를 포함한 chat stream을 시작한다.
4. response chunk에서 functionCalls가 나오면 `ToolCallRequestInfo` event를 낸다.
5. 상위 loop가 registry에서 tool invocation을 찾아 confirmation/execute를 수행한다.
6. tool result가 다음 Gemini turn의 input/context에 들어간다.

### Context management 관점

Gemini CLI는 `GeminiChat` history와 `Turn` event stream을 분리한다. 사용자는 prompt를 제공하고, CLI는 tool call request/result를 이벤트로 노출해 UI/runner가 실행과 재주입을 조율한다.
