# Goose Architecture

## PRD 연결점

Goose는 agent가 provider와 `ExtensionManager`를 보유하고, extension clients를 통해 MCP-style tool/resource/prompt 기능을 관리한다. Chapter 4의 MCP client layer가 `ExtensionManager`로 product runtime 안에 들어간 형태다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Agent | `agents/goose/crates/goose/src/agents/agent.rs:110`, `:140`, `:207`, `:553`, `:921`, `:1004`, `:1370`, `:1453`, `:2066` |
| ExtensionManager | `agents/goose/crates/goose/src/agents/extension_manager.rs:117`, `:122`, `:593`, `:644`, `:921`, `:1000`, `:1373`, `:1496`, `:1556` |
| MCP client | `agents/goose/crates/goose/src/agents/mcp_client.rs:391`, `:415`, `:601`, `:744` |
| Provider trait | `agents/goose/crates/goose/src/providers/base.rs:545`, `:568`, `:831`, `:842`, `:993` |
| Messages | `agents/goose/crates/goose/src/conversation/message.rs:81`, `:128`, `:188`, `:218`, `:219`, `:487`, `:772`, `:882` |
| Tool approvals | `agents/goose/crates/goose/src/agents/tool_execution.rs:76`, `:77` |

## 런타임 객체 모델

- `Agent`는 `SharedProvider`, `ExtensionManager`, conversation state를 가진다.
- `ExtensionManager`는 extension client 목록, prefixed tool list, resources, prompts, dispatch를 관리한다.
- `mcp_client`는 실제 MCP transport 연결과 `CallToolRequestParams` 전송을 담당한다.
- `Provider`는 model completion stream을 만들고 tool request content를 반환한다.
- `ToolRequest`, `ToolResponse`, `FrontendToolRequest`가 conversation message content variant로 저장된다.

## 툴/MCP 호출 시퀀스

1. extension 설정이 `ExtensionManager.add_extension()`/`add_client()`로 연결된다.
2. `Agent.list_tools()`가 `ExtensionManager.get_prefixed_tools()`에서 provider에 넘길 tool list를 만든다.
3. `Agent.reply()`가 provider `complete()`를 호출하고 stream을 수집한다.
4. 모델 응답의 `ToolRequest`는 frontend request와 extension request로 분류된다.
5. approval이 필요한 요청은 `handle_approval_tool_requests()`를 거친다.
6. extension tool은 `ExtensionManager.dispatch_tool_call()`이 올바른 client로 `call_tool`을 보내고 `ToolResponse`를 conversation에 넣는다.

## PRD 관찰점

- Goose는 MCP 서버를 extension으로 추상화하고 tool name을 prefix해 product namespace 충돌을 줄인다.
- tool request/response가 conversation content type으로 들어가 result injection이 명시적이다.
- approvals는 agent reply loop 안에서 extension dispatch 직전에 처리된다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 Goose가 해주는 것

| 구분 | 사용자가 제공 | Goose 런타임이 생성/관리 |
| --- | --- | --- |
| Provider/session | provider config, user message, session config | `Agent.reply()`, session manager, message stream |
| Extensions/MCP | extension config, allowed tools/resources | `ExtensionManager`, prefixed tools, MCP clients |
| Context | conversation history, prompt manager instructions | `MessageContent`, ToolRequest/ToolResponse history |
| Approval | mode/policy/user response | `ToolConfirmationRouter`, approval handling |

### 객체 포함 관계

- `Agent`
  - `provider`
  - `config`
  - `extension_manager`
  - `prompt_manager`
  - `tool_confirmation_router`
  - tool result channels
- `ExtensionManager`
  - extension clients
  - prefixed tool/resource/prompt registry

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `Message` | user/provider/tool -> session history | content variants |
| `ToolRequest` | provider -> agent loop | tool call id/name/arguments |
| `CallToolRequestParams` | agent/manager -> MCP client | name, arguments |
| `ToolCallResult` | extension client -> manager/agent | content/result/error |
| `ToolResponse` | agent -> conversation history | matching id, result content |

### 코드 스니펫

Agent는 provider와 ExtensionManager를 함께 포함한다.

```rust
// agents/goose/crates/goose/src/agents/agent.rs:140
pub struct Agent {
    pub(super) provider: SharedProvider,
    pub config: AgentConfig,
    pub extension_manager: Arc<ExtensionManager>,
    pub tool_confirmation_router: ToolConfirmationRouter,
}
```

Tool dispatch는 prefixed name을 실제 extension/tool name으로 해석한 뒤 client에 보낸다.

```rust
// agents/goose/crates/goose/src/agents/extension_manager.rs:1496
pub async fn dispatch_tool_call(&self, ctx: &ToolCallContext,
                                tool_call: CallToolRequestParams,
                                cancellation_token: CancellationToken) -> Result<ToolCallResult> {
    let resolved = self.resolve_tool(&ctx.session_id, &tool_name_str).await?;
    let client = resolved.client.clone();
}
```

### 입력에서 출력까지

1. 사용자는 Goose session에 message를 보낸다.
2. Agent는 provider에 conversation context와 prefixed tool list를 제공한다.
3. provider가 `ToolRequest` content를 포함한 message stream을 만든다.
4. Agent는 frontend tool과 extension/MCP tool을 분류한다.
5. approval이 필요한 call은 confirmation router를 거친다.
6. `ExtensionManager.dispatch_tool_call()`이 MCP client에 위임하고 `ToolResponse`를 history에 넣는다.

### Context management 관점

Goose는 tool request/response를 conversation message content variant로 저장한다. 따라서 context는 단순 string transcript가 아니라 `MessageContent` 타입들의 sequence이며, ExtensionManager가 tool namespace와 외부 MCP context를 붙인다.
