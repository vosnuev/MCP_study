# Claude Agent SDK Python Architecture

## PRD 연결점

Claude Agent SDK Python은 독립 모델 루프라기보다 Claude Code CLI와 연결되는 transport SDK다. Chapter 4에도 직접 연결되지만, Chapter 2 관점에서는 tool surface, permission gate, MCP config가 SDK 옵션과 CLI transport를 통해 외부 런타임으로 전달되는 사례다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Query API | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/query.py:11` |
| Client lifecycle | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/client.py:26`, `:194`, `:282`, `:318` |
| Options와 메시지 타입 | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/types.py:24`, `:119`, `:175`, `:191`, `:549`, `:875`, `:884`, `:905`, `:920`, `:1452`, `:1466`, `:1483`, `:1490`, `:1527`, `:1553` |
| SDK MCP server | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/__init__.py:303` |
| CLI subprocess transport | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/_internal/transport/subprocess_cli.py:200`, `:234`, `:247`, `:262`, `:267`, `:289` |
| Control protocol | `frameworks/claude-agent-sdk-python/src/claude_agent_sdk/_internal/query.py:330`, `:345`, `:515` |

## 런타임 객체 모델

- `ClaudeAgentOptions`가 model, tools, allowed/disallowed tools, MCP servers, permission mode, hooks를 담는다.
- `ClaudeSDKClient`는 옵션을 검증하고 subprocess transport를 통해 Claude Code CLI를 실행한다.
- `SubprocessCLITransport`는 옵션을 CLI flags와 `--mcp-config` JSON으로 직렬화한다.
- `ToolUseBlock`, `ToolResultBlock`, `ServerToolUseBlock`, `ServerToolResultBlock`은 stream-json 메시지의 툴 관련 블록이다.
- `create_sdk_mcp_server()`는 Python 함수들을 in-process MCP server로 감싸 SDK MCP config에 넣는다.

## 툴 호출 시퀀스

1. 사용자는 `ClaudeAgentOptions`에 tools, MCP servers, permission mode를 지정한다.
2. `ClaudeSDKClient.connect()`가 옵션과 SDK MCP server instance를 정리한다.
3. `SubprocessCLITransport`가 Claude Code CLI 명령을 만들고 allowed/disallowed tools, permission prompt, MCP config를 인자로 넘긴다.
4. 실제 모델 루프와 툴 호출 orchestration은 CLI 쪽에서 진행된다.
5. SDK는 stream-json을 읽어 `AssistantMessage`, `ToolUseBlock`, `ToolResultBlock` 등 dataclass로 변환해 사용자에게 yield한다.
6. in-process SDK MCP 서버가 있으면 control protocol이 JSON-RPC 요청을 Python SDK process로 다시 라우팅한다.

## PRD 관찰점

- SDK는 framework 내부 loop보다 product host와 transport boundary를 설명할 때 더 유용하다.
- permission은 `can_use_tool` 제어 요청과 permission prompt tool로 SDK/CLI 경계를 넘는다.
- MCP config는 Python 객체에서 CLI JSON config로 변환되어 실제 host 런타임에 부착된다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 SDK/CLI가 해주는 것

| 구분 | 개발자가 제공 | SDK/Claude Code가 생성/관리 |
| --- | --- | --- |
| Options | `ClaudeAgentOptions(tools, allowed_tools, mcp_servers, permission_mode, system_prompt, session_id)` | CLI flags, settings, MCP config JSON |
| MCP | external MCP config 또는 `create_sdk_mcp_server()` | SDK server bridge, JSON-RPC routing, CLI MCP host lifecycle |
| Context | prompt/query, `resume`, `continue_conversation`, `add_dirs` | Claude Code session/history/tool loop |
| Tool permission | allowed/disallowed/permission prompt callbacks | `can_use_tool` control request와 permission mode enforcement |

### 객체 포함 관계

- Python caller
  - `ClaudeAgentOptions`
    - `tools`
    - `allowed_tools`
    - `mcp_servers`
    - `permission_mode`
  - `ClaudeSDKClient`
    - subprocess transport
    - stream parser
    - control protocol handlers
- Claude Code CLI
  - actual agent loop
  - MCP host
  - permission enforcement

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `ClaudeAgentOptions` | developer -> SDK transport | tools, allowed_tools, mcp_servers, permission_mode, session_id |
| `McpServerConfig` | developer/SDK -> CLI | server name, command/url/type, sdk instance stripped for CLI |
| CLI flags | SDK transport -> Claude Code | `--allowedTools`, `--mcp-config`, `--permission-mode` |
| `ToolUseBlock`/`ToolResultBlock` | Claude Code -> SDK stream | tool name/id/input and result content |
| control request | CLI -> SDK | permission request or SDK MCP JSON-RPC |

### 코드 스니펫

옵션 객체 자체가 개발자가 주입하는 주요 DTO다.

```python
# frameworks/claude-agent-sdk-python/src/claude_agent_sdk/types.py:1452
@dataclass
class ClaudeAgentOptions:
    tools: list[str] | ToolsPreset | None = None
    allowed_tools: list[str] = field(default_factory=list)
    system_prompt: str | SystemPromptPreset | SystemPromptFile | None = None
    mcp_servers: dict[str, McpServerConfig] | str | Path = field(default_factory=dict)
    permission_mode: PermissionMode | None = None
```

SDK는 이 옵션을 Claude Code CLI 인자로 바꾼다.

```python
# frameworks/claude-agent-sdk-python/.../subprocess_cli.py:238
if effective_allowed_tools:
    cmd.extend(["--allowedTools", ",".join(effective_allowed_tools)])
if self._options.permission_mode:
    cmd.extend(["--permission-mode", self._options.permission_mode])
```

MCP config는 CLI가 이해하는 JSON으로 직렬화된다.

```python
# frameworks/claude-agent-sdk-python/.../subprocess_cli.py:289
if self._options.mcp_servers:
    servers_for_cli[name] = {k: v for k, v in config.items() if k != "instance"}
    cmd.extend(["--mcp-config", json.dumps({"mcpServers": servers_for_cli})])
```

### 입력에서 출력까지

1. 개발자는 Python SDK 옵션과 query를 구성한다.
2. SDK는 옵션을 CLI 인자와 MCP config JSON으로 변환한다.
3. Claude Code CLI가 실제 model/tool loop를 실행한다.
4. CLI stream-json의 tool use/result block이 SDK dataclass로 파싱된다.
5. SDK MCP server가 있으면 CLI의 MCP request가 Python process의 handler로 라우팅된다.
6. SDK 사용자는 message stream을 consume하고, 권한 요청이 오면 callback/control path로 응답한다.

### Context management 관점

Python SDK는 context owner가 아니라 transport owner다. session history, tool result injection, MCP host loop는 Claude Code CLI가 관리하고, Python SDK는 session id/resume/system prompt/additional dirs와 message stream boundary를 제공한다.
