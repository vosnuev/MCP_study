# OpenClaw Architecture

## PRD 연결점

OpenClaw에는 두 MCP surface가 있다. 하나는 embedded agent가 외부 MCP servers를 `bundle-mcp` tool runtime으로 붙여 모델-visible `AnyAgentTool`로 사용하는 host path이고, 다른 하나는 OpenClaw channel/plugin tools를 MCP server로 외부에 노출하는 product server path다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Embedded agent runner | `agents/openclaw/src/agents/pi-embedded-runner/run.ts:239`, `:838`, `:2234`, `:2268`, `:2269` |
| Attempt backend | `agents/openclaw/src/agents/pi-embedded-runner/run/backend.ts:4` |
| Attempt tool assembly | `agents/openclaw/src/agents/pi-embedded-runner/run/attempt.ts:688`, `:748`, `:856`, `:880`, `:922`, `:1314`, `:1320`, `:1350`, `:1360`, `:1573`, `:1770`, `:3151` |
| Core tool catalog | `agents/openclaw/src/agents/tool-catalog.ts:13`, `:30`, `:310`, `:321`, `:355`, `:372`, `:392` |
| Tool interface | `agents/openclaw/src/agents/tools/common.ts:13`, `:31`, `:57`, `:75`, `:247`, `:262`, `:289` |
| Bundle MCP runtime | `agents/openclaw/src/agents/pi-bundle-mcp-runtime.ts:181`, `:205`, `:347`, `:351`, `:358`, `:377`, `:581` |
| Bundle MCP materialization | `agents/openclaw/src/agents/pi-bundle-mcp-materialize.ts:64`, `:74`, `:80`, `:114`, `:116`, `:160`, `:166` |
| MCP stdio launch config | `agents/openclaw/src/agents/mcp-stdio.ts:14`, `:47` |
| MCP server export | `agents/openclaw/src/mcp/tools-stdio-server.ts:9`, `:16`, `:18` |
| Plugin tool MCP server | `agents/openclaw/src/mcp/plugin-tools-handlers.ts:21`, `:37`, `:44`, `:53` |
| Channel MCP bridge | `agents/openclaw/src/mcp/channel-server.ts:20`, `:33`, `:50`; `agents/openclaw/src/mcp/channel-tools.ts:23`, `:143`, `:159`, `:172`; `agents/openclaw/src/mcp/channel-bridge.ts:44`, `:171`, `:204`, `:219`, `:242`, `:247`, `:306`, `:333`, `:402` |

## 런타임 객체 모델

- `runEmbeddedPiAgent()`는 session lane/global lane, model selection, auth, workspace, hook, failover state를 준비한다.
- `runEmbeddedAttemptWithBackend()`는 selected harness로 한 번의 model attempt를 실행한다.
- attempt 내부에서 `createOpenClawCodingTools()`와 plugin/client tools가 `AnyAgentTool` 목록을 만든다.
- `createSessionMcpRuntime()`은 session-scoped MCP clients와 catalog cache를 보유한다.
- `materializeBundleMcpToolsForRun()`은 MCP catalog tool을 provider-safe name의 `AnyAgentTool.execute()` wrapper로 바꾼다.
- `createToolsMcpServer()`와 `createPluginToolsMcpHandlers()`는 반대로 OpenClaw tools를 MCP server protocol로 노출한다.
- `OpenClawChannelBridge`는 Gateway client를 통해 sessions/messages/approvals를 MCP channel tools에 연결한다.

## 툴/MCP 호출 시퀀스

Host path:

1. embedded agent run이 workspace/session/config를 기준으로 attempt를 시작한다.
2. attempt가 core tools와 plugin tools를 만든 뒤 `bundle-mcp`가 활성화되어 있으면 session MCP runtime을 가져온다.
3. `createSessionMcpRuntime().getCatalog()`가 MCP servers를 연결하고 `listTools()` 결과를 catalog에 저장한다.
4. `materializeBundleMcpToolsForRun()`이 각 MCP tool을 `AnyAgentTool`로 변환하고 `execute()`에서 `runtime.callTool()`을 호출하게 만든다.
5. model stream이 client tool call을 감지하면 pending tool call meta를 남기고, tool execution path가 해당 `AnyAgentTool.execute()`를 호출한다.
6. 결과는 agent session transcript/tool result로 들어가 다음 model attempt에 이어진다.

Server path:

1. `createToolsMcpServer()`는 `AnyAgentTool[]`을 MCP `ListTools`/`CallTool` handler로 노출한다.
2. `createPluginToolsMcpHandlers()`는 owner-only tools를 제외하고 before-tool-call hook wrapper를 적용한다.
3. channel MCP server는 `OpenClawChannelBridge`로 Gateway에 연결한 뒤 conversations/messages/permissions tools를 등록한다.
4. 외부 MCP host가 tool을 호출하면 handler가 OpenClaw Gateway request 또는 local tool execute로 위임한다.

## PRD 관찰점

- OpenClaw는 agent host가 MCP를 소비하는 경로와 product가 MCP server가 되는 경로를 모두 가진다.
- MCP runtime이 session-scoped이고 idle TTL/lease를 관리하므로 long-lived product session과 MCP connection lifecycle의 연결 사례로 쓰기 좋다.
- provider-safe name materialization, reserved-name 충돌 처리, before-tool-call hook 재사용이 product integration 계층의 핵심이다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 OpenClaw가 해주는 것

| 구분 | 사용자가 제공 | OpenClaw 런타임이 생성/관리 |
| --- | --- | --- |
| Agent run | prompt/session/workspace/config/model/profile | lanes, runtime plan, auth, failover, transcript |
| Tool surface | tool profile, plugins, MCP config, allowlist | `AnyAgentTool[]`, `SessionMcpRuntime`, materialized MCP tools |
| MCP host path | `mcp` config in workspace/config | MCP clients, catalog, safe tool names, leases/TTL |
| MCP server path | local tools/channel gateway | stdio MCP server, ListTools/CallTool handlers, Gateway bridge |

### 객체 포함 관계

- `runEmbeddedPiAgent()`
  - session/global lanes
  - workspace/config/model/auth state
  - attempt loop
- `runEmbeddedAttempt`
  - core tools
  - client tools
  - bundle MCP runtime
  - model stream wrappers
- `SessionMcpRuntime`
  - server sessions
  - catalog
  - `callTool()`
- `AnyAgentTool`
  - name/label/description/parameters
  - `execute(toolCallId, input)`

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `AnyAgentTool` | core/plugin/MCP materializer -> model runtime | name, label, description, parameters, execute |
| `McpToolCatalog` | `SessionMcpRuntime.getCatalog()` -> materializer | servers, tools, inputSchema, safeServerName |
| model client tool call | model stream -> attempt runtime | name, params/arguments, stop reason |
| `CallToolResult` | MCP server -> `toAgentToolResult()` | content, structuredContent, isError |
| transcript/tool result | tool executor -> session | content and details for next model turn |

### 코드 스니펫

Attempt는 기존 tools와 client tools의 name을 reserved로 두고 MCP tools를 materialize한다.

```ts
// agents/openclaw/src/agents/pi-embedded-runner/run/attempt.ts:854
const tools = normalizeAgentRuntimeTools({ runtimePlan: params.runtimePlan, tools: toolsEnabled ? toolsRaw : [], ... });
const bundleMcpSessionRuntime = bundleMcpEnabled
  ? await getOrCreateSessionMcpRuntime({ sessionId: params.sessionId, sessionKey: params.sessionKey, workspaceDir: effectiveWorkspace, cfg: params.config })
  : undefined;
const bundleMcpRuntime = bundleMcpSessionRuntime
  ? await materializeBundleMcpToolsForRun({ runtime: bundleMcpSessionRuntime, reservedToolNames: [...tools.map((tool) => tool.name)] })
  : undefined;
```

MCP catalog tool은 `AnyAgentTool`로 바뀌며 execute에서 MCP call을 수행한다.

```ts
// agents/openclaw/src/agents/pi-bundle-mcp-materialize.ts:109
const agentTool: AnyAgentTool = {
  name: safeToolName,
  description: tool.description || tool.fallbackDescription,
  parameters: tool.inputSchema,
  execute: async (_toolCallId, input) => {
    const result = await params.runtime.callTool(tool.serverName, tool.toolName, input);
    return toAgentToolResult({ serverName: tool.serverName, toolName: tool.toolName, result });
  },
};
```

반대 방향으로 OpenClaw tools를 MCP server로 내보낼 때는 handlers가 ListTools/CallTool을 맡는다.

```ts
// agents/openclaw/src/mcp/tools-stdio-server.ts:9
export function createToolsMcpServer(params: { name: string; tools: AnyAgentTool[] }): Server {
  const handlers = createPluginToolsMcpHandlers(params.tools);
  server.setRequestHandler(ListToolsRequestSchema, handlers.listTools);
  server.setRequestHandler(CallToolRequestSchema, async (request) => handlers.callTool(request.params));
}
```

### 입력에서 출력까지

1. user/channel input이 embedded agent run으로 들어간다.
2. runtime plan이 core/plugin/client tools를 만든다.
3. bundle MCP가 켜져 있으면 session MCP runtime이 MCP servers를 연결하고 catalog를 만든다.
4. catalog tool은 provider-safe `AnyAgentTool`로 materialize된다.
5. model stream에서 tool call이 감지되면 해당 `AnyAgentTool.execute()`가 실행된다.
6. MCP result는 agent tool result로 변환되어 transcript에 들어가 다음 model attempt에 쓰인다.

### Context management 관점

OpenClaw는 session-scoped MCP runtime과 transcript를 같이 관리한다. 개발자/사용자는 config와 allowlist를 제공하고, 런타임은 MCP connection lifecycle, safe naming, tool result transcript insertion을 담당한다.
