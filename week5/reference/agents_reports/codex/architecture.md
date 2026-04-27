# Codex Architecture

## PRD 연결점

Codex는 Rust core가 turn-scoped model session을 만들고, local tools/dynamic tools/MCP tools를 Responses API tool JSON으로 조립한다. Chapter 4의 host-runtime MCP client layer와 product tool registry가 명확히 분리되어 있다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Thread runtime | `agents/codex/codex-rs/core/src/codex_thread.rs:76`, `:85`, `:99`, `:164`, `:308`, `:439` |
| Model client session | `agents/codex/codex-rs/core/src/client.rs:1`, `:130`, `:203`, `:331`, `:440`, `:840` |
| Tool registry plan | `agents/codex/codex-rs/tools/src/tool_registry_plan.rs:73`, `:194`, `:263`, `:300`, `:311`, `:488`, `:505`, `:569` |
| MCP manager | `agents/codex/codex-rs/codex-mcp/src/mcp_connection_manager.rs:202`, `:666`, `:890`, `:906`, `:952`, `:1098`, `:1523`, `:1581`, `:1601`, `:1728` |
| MCP tool call path | `agents/codex/codex-rs/core/src/mcp_tool_call.rs` |

## 런타임 객체 모델

- `CodexThread`는 사용자 submit, queued input, turn 작업을 session으로 넘기는 상위 thread actor다.
- `ModelClientSession`은 한 turn 동안 모델 요청 상태와 Responses API stream을 관리한다.
- `tool_registry_plan`은 local tools, deferred MCP tools, dynamic tools, agent job tools를 하나의 tool plan으로 만든다.
- `McpConnectionManager`는 configured MCP servers의 연결, tool/resource/prompt listing, cache refresh, `call_tool` dispatch를 담당한다.
- Responses API용 `prompt.tools` JSON이 모델-visible tool surface다.

## 툴/MCP 호출 시퀀스

1. `CodexThread.submit()`이 사용자 op를 session queue에 넣는다.
2. turn 시작 시 `ModelClientSession`이 instructions, history, tool plan을 조립한다.
3. `tool_registry_plan`이 `ToolsConfig`와 MCP manager 상태를 기준으로 Responses API tool JSON을 생성한다.
4. 모델 stream에서 tool call이 오면 core tool dispatcher가 로컬 tool 또는 MCP tool call path로 분기한다.
5. MCP call은 `McpConnectionManager.call_tool()`이 server/tool을 찾아 MCP client에 위임한다.
6. 결과는 model input item/turn state로 들어가 다음 모델 step에 주입된다.

## PRD 관찰점

- Codex는 MCP tool discovery/cache와 model tool JSON 생성이 분리되어 있어 Chapter 4의 product host 구조를 설명하기 좋다.
- turn-scoped session과 `X_CODEX_TURN_STATE_HEADER`는 모델 호출 단위가 제품 런타임 상태와 묶이는 방식을 보여준다.
- MCP resources/prompts도 manager에 있지만 모델-visible path는 tool plan에서 선별된다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 Codex가 해주는 것

| 구분 | 사용자가 제공 | Codex 런타임이 생성/관리 |
| --- | --- | --- |
| Thread input | `Op`/user message, config, tool permissions | `CodexThread`, queued input, turn-scoped session |
| Prompt/context | user task, files/context from tools, instructions | `Prompt` with `base_instructions`, formatted input/history, tool plan |
| Tool surface | config-defined MCP servers, enabled built-in capabilities | Responses API `tools` JSON, MCP manager cache, dispatch handlers |
| Result | tool output or MCP result | Response input items/turn state/history for next model step |

### 객체 포함 관계

- `CodexThread`
  - `Codex`
    - session
    - config/tools policy
    - MCP connection manager
- `ModelClientSession`
  - prompt
  - model info
  - Responses API request
- `ToolRegistryPlan`
  - local tool specs
  - MCP resource/tool specs
  - handler map

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `Op` | UI/CLI -> `CodexThread.submit()` | user command/input/control operation |
| `Prompt` | session -> model client | `base_instructions`, formatted input/history, `tools` |
| Responses `tools` JSON | tool registry plan -> OpenAI Responses API | tool type/name/schema/metadata |
| MCP `CallToolResult` | MCP server -> Codex dispatcher | content, structured content, error flag |
| response input item | tool dispatcher -> next model turn | tool call id/result content |

### 코드 스니펫

Thread는 user op를 Codex session으로 넘기는 얇은 conduit다.

```rust
// agents/codex/codex-rs/core/src/codex_thread.rs:76
pub struct CodexThread { pub(crate) codex: Codex, rollout_path: Option<PathBuf>, ... }
impl CodexThread {
    pub async fn submit(&self, op: Op) -> CodexResult<String> {
        self.codex.submit(op).await
    }
}
```

모델 요청 직전 prompt에서 instructions/input/tools JSON이 만들어진다.

```rust
// agents/codex/codex-rs/core/src/client.rs:438
let instructions = prompt.base_instructions.text.clone();
let input = prompt.get_formatted_input();
let tools = create_tools_json_for_responses_api(&prompt.tools)?;
```

MCP 호출은 server/tool pair와 arguments DTO를 manager가 받는다.

```rust
// agents/codex/codex-rs/codex-mcp/src/mcp_connection_manager.rs:1089
pub async fn call_tool(&self, server: &str, tool: &str,
                       arguments: Option<serde_json::Value>, meta: Option<serde_json::Value>)
                       -> Result<CallToolResult> {
    let client = self.client_by_name(server).await?;
    client.client.call_tool(tool.to_string(), arguments, meta, client.tool_timeout).await?;
}
```

### 입력에서 출력까지

1. 사용자가 thread에 `Op`를 submit한다.
2. Codex session은 history와 system instructions를 `Prompt`로 조립한다.
3. tool registry plan이 built-in/dynamic/MCP tool specs를 Responses API JSON으로 바꾼다.
4. 모델은 tool call을 stream으로 반환한다.
5. Codex dispatcher가 local tool 또는 `McpConnectionManager.call_tool()`로 실행한다.
6. result item이 turn state에 들어가 다음 Responses API input으로 재전송된다.

### Context management 관점

Codex에서 context는 `Prompt`와 turn state가 중심이다. 사용자는 task와 승인/설정을 제공하지만, 어떤 history와 tool result가 모델 input에 재삽입되는지는 `ModelClientSession`과 session runtime이 관리한다.
