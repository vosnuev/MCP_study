# Hermes Agent Architecture

## PRD 연결점

Hermes Agent는 OpenAI-compatible chat completions loop에서 `model_tools`가 tool schema provider와 dispatcher 역할을 동시에 수행한다. MCP는 `tools/mcp_tool.py`가 external MCP servers를 discovery해 Hermes `ToolRegistry`에 동적 등록하는 방식으로 붙는다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Tool discovery/schema/dispatch | `agents/hermes-agent/model_tools.py:45`, `:82`, `:141`, `:143`, `:203`, `:355`, `:494`, `:571`, `:578`, `:583`, `:589`, `:594` |
| ToolRegistry | `agents/hermes-agent/tools/registry.py:76`, `:100`, `:176`, `:193`, `:229`, `:292`, `:326`, `:349` |
| MCP client support | `agents/hermes-agent/tools/mcp_tool.py:3`, `:46`, `:56`, `:175`, `:176`, `:179`, `:186`, `:2767`, `:2795`, `:2816`, `:2922` |
| CLI loop | `agents/hermes-agent/cli.py:698`, `:735`, `:1794`, `:1954`, `:3017`, `:3440`, `:3607`, `:3642`, `:4185`, `:4330`, `:4636`, `:4640`, `:4890`, `:7209`, `:7265`, `:7308` |
| Hermes as MCP server | `agents/hermes-agent/mcp_serve.py:431`, `:452`, `:508`, `:541`, `:597`, `:649`, `:836` |
| Mini SWE loop | `agents/hermes-agent/mini_swe_runner.py:160`, `:220`, `:237`, `:477`, `:489`, `:540` |

## 런타임 객체 모델

- `ToolRegistry`는 `ToolEntry`를 이름별로 보관하고 `register()`/`dispatch()`를 제공한다.
- built-in tool modules는 import 시 `registry.register()`로 self-register한다.
- `tools/mcp_tool.py`는 config의 `mcp_servers`를 읽고 stdio 또는 HTTP transport MCP clients를 background loop에서 유지한다.
- discovered MCP tools는 `mcp-<server>` toolset으로 registry에 등록된다.
- `model_tools.get_tool_definitions()`는 enabled toolsets 기준으로 OpenAI tool schema 목록을 만든다.
- `model_tools.handle_function_call()`은 args coercion 후 `registry.dispatch()`로 실제 tool handler를 호출한다.

## 툴/MCP 호출 시퀀스

1. CLI 시작 시 built-in tools가 import되고 MCP discovery가 시도된다.
2. `discover_mcp_tools()`가 config를 읽어 MCP servers를 연결하고 tool schema를 registry에 등록한다.
3. CLI loop가 `get_tool_definitions(enabled_toolsets=...)`로 모델 요청의 `tools` 배열을 만든다.
4. 모델 응답의 `tool_calls`를 순회하며 각 call의 name/arguments를 추출한다.
5. `handle_function_call()`이 schema 기반 coercion과 toolset policy를 거쳐 `registry.dispatch()`를 호출한다.
6. tool result message가 conversation history에 append되고 모델 루프가 계속된다.

## PRD 관찰점

- Hermes는 MCP tool도 registry에 들어오면 built-in tool과 같은 dispatch 경로를 사용한다.
- MCP reload/watch path가 있어 product runtime 중 tool surface가 갱신될 수 있다.
- `mcp_serve.py`는 반대로 Hermes 자체 채널 기능을 MCP server로 노출하는 별도 product surface다.

<!-- detail-v2 -->
## 상세 보강

### 사용자가 제공하는 것과 Hermes가 해주는 것

| 구분 | 사용자가 제공 | Hermes 런타임이 생성/관리 |
| --- | --- | --- |
| CLI/session | user prompt, enabled toolsets, config.yaml | conversation history, tool definitions, cleanup/reload |
| Tool registry | built-in modules/plugins/MCP config | `ToolRegistry`, schema filtering, dispatch hooks |
| MCP | `mcp_servers` config | background MCP loop, server tasks, dynamic registry entries |
| Tool result | tool handler return string/JSON | OpenAI tool response message, post-tool hooks |

### 객체 포함 관계

- `HermesCLI`
  - conversation history
  - enabled toolsets
  - model client/options
- `model_tools`
  - `get_tool_definitions()`
  - `handle_function_call()`
- `ToolRegistry`
  - `ToolEntry`
  - schema
  - handler
- `tools.mcp_tool`
  - MCP server tasks
  - registered MCP tool names

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| OpenAI tool definition dict | registry -> chat completions request | type=function, function.name, description, parameters |
| OpenAI `tool_calls` | model -> CLI loop | id, function.name, function.arguments |
| `function_args` dict | CLI -> `handle_function_call()` | parsed/coerced JSON args |
| registry schema | tool module/MCP -> `ToolRegistry` | name, toolset, schema, handler |
| tool result string | registry -> CLI history | JSON/text content for tool role message |

### 코드 스니펫

Tool definitions는 enabled/disabled toolsets를 기준으로 모델 요청용 dict가 된다.

```python
# agents/hermes-agent/model_tools.py:203
def get_tool_definitions(enabled_toolsets=None, disabled_toolsets=None, quiet_mode=False) -> list[dict]:
    tools_to_include: set = set()
    if enabled_toolsets is not None:
        for toolset_name in enabled_toolsets:
            resolved = resolve_toolset(toolset_name)
            tools_to_include.update(resolved)
```

모델 tool call은 args coercion과 hook을 거쳐 registry dispatch로 간다.

```python
# agents/hermes-agent/model_tools.py:494
def handle_function_call(function_name: str, function_args: dict, task_id=None, tool_call_id=None, ...):
    function_args = coerce_tool_args(function_name, function_args)
    _dispatch_start = time.monotonic()
    result = registry.dispatch(function_name, function_args, task_id=task_id, user_task=user_task)
```

MCP discovery는 서버를 연결한 뒤 registry에 tool을 등록한다.

```python
# agents/hermes-agent/tools/mcp_tool.py:2767
def discover_mcp_tools() -> list[str]:
    servers = _load_mcp_config()
    tool_names = register_mcp_servers(servers)
    return tool_names
```

### 입력에서 출력까지

1. CLI가 built-in tool modules와 MCP discovery를 수행한다.
2. registry에 tool schema/handler가 등록된다.
3. `get_tool_definitions()`가 OpenAI-compatible `tools` 배열을 만든다.
4. 모델 응답의 `tool_calls`를 CLI loop가 순회한다.
5. `handle_function_call()`이 args를 보정하고 `registry.dispatch()`를 호출한다.
6. result string이 tool role message로 history에 들어가 다음 chat completions call에 포함된다.

### Context management 관점

Hermes는 conversation history를 CLI가 직접 들고 간다. tool registry는 실행 표면이고, context 재주입은 tool result message를 history에 append하는 방식이다. MCP reload가 가능하므로 tool surface는 session 중에도 바뀔 수 있다.
