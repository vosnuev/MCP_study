# Python MCP Server Assignment Template

이번 템플릿은 Week 5 과제를 설명하기 위한 **공식 Python MCP SDK 기반 local stdio MCP server** 예시입니다.

이 디렉토리는 수업 중 데모와 참고용입니다. 실제 과제 작업은 [../workspace](../workspace)에서 진행합니다.

수업의 최종 목표는 MCP server를 단순히 실행하는 것이 아니라, 본인이 사용하는 Codex, Claude Code, Gemini CLI, OpenCode, Cline, goose 또는 agent framework에 연결해서 discovery / invocation이 실제로 일어나는 것을 확인하는 것입니다.

## 목표

- `uv` 기반 Python 프로젝트로 시작한다.
- Model Context Protocol에서 관리하는 공식 Python SDK인 `mcp[cli]`를 사용한다.
- local stdio MCP server를 만든다.
- tools, resources, prompts를 최소 요구사항으로 포함한다.
- Inspector 또는 Postman으로 디버깅한 뒤 실제 agent client에 연결한다.

## 이 템플릿의 의도

- `src/study_mcp_server/main.py`
  MCP server 선언부입니다. `FastMCP` 인스턴스를 만들고 tool / resource / prompt를 등록한 뒤 stdio transport로 실행합니다.
- `src/study_mcp_server/study_logic.py`
  MCP와 직접 관계없는 비즈니스 로직 예시입니다. 실제 과제에서는 이 파일에 본인의 검색, 요약, 파일 읽기, repo helper 같은 기능을 넣으면 됩니다.

`FastMCP`는 공식 Python SDK가 제공하는 high-level server API입니다. 이 템플릿은 low-level protocol 메시지를 직접 조립하지 않고, 수업 과제에 필요한 capability 선언과 stdio 실행 흐름을 먼저 익히는 데 초점을 둡니다.

## FastMCP 생성자에서 볼 수 있는 주요 옵션

현재 템플릿에서는 `name`, `instructions`, `log_level`만 사용합니다.

```python
mcp = FastMCP(
    "Study MCP Server",
    instructions="...",
    log_level="INFO",
)
```

수업 과제에서 자주 이해하면 좋은 옵션:

- `name`
  Inspector나 client에 표시되는 서버 이름입니다.
- `instructions`
  client/model에게 전달할 서버 사용 설명입니다.
- `debug`, `log_level`
  개발 중 로그 출력을 조정할 때 사용합니다.
- `host`, `port`, `sse_path`, `streamable_http_path`
  `sse` 또는 `streamable-http` transport로 띄울 때의 HTTP 서버 설정입니다.
- `json_response`, `stateless_http`
  HTTP transport 응답 형식과 상태 관리 방식을 조정합니다.
- `warn_on_duplicate_tools`, `warn_on_duplicate_resources`, `warn_on_duplicate_prompts`
  같은 이름의 capability를 중복 등록했을 때 경고할지 정합니다.
- `auth`, `transport_security`
  remote server로 운영할 때 인증/보안 설정에 사용합니다.

이번 과제는 local coding agent 연결이 목적이므로 `mcp.run(transport="stdio")`만 사용합니다.

FastMCP에는 `tool`, `resource`, `prompt` 외에도 completion, custom route 같은 고급 기능이 있지만, Week 5 과제에서는 MCP의 기본 capability를 확실히 이해하는 것이 우선입니다.

## 권장 시작 명령

공식 Python SDK 기준으로는 `mcp[cli]`를 dependency에 추가하는 흐름이 가장 자연스럽습니다.

```bash
uv init my-study-mcp
cd my-study-mcp
uv add "mcp[cli]"
```

## 템플릿 파일 구조

```text
template
├── pyproject.toml
├── README.md
├── src
│   └── study_mcp_server
│       ├── main.py
│       └── study_logic.py
```

`.env.example`은 일부러 두지 않았습니다. 현재 예시는 환경 변수를 로딩하지 않기 때문입니다. API key나 토큰이 필요한 서버를 만들 때만 `python-dotenv` 또는 client 실행 환경 설정을 추가하세요.

## 실행

repository root에서 실행할 때:

```bash
uv sync --project week5/assignment/template
uv run --project week5/assignment/template study-mcp-server
```

템플릿 디렉토리 안에서 실행할 때:

```bash
uv sync
uv run study-mcp-server
```

MCP server는 stdio transport로 실행되므로, 터미널에서 직접 실행하면 대기 상태처럼 보이는 것이 정상입니다. 실제 확인은 Inspector, Postman, 또는 agent client에서 하는 편이 좋습니다.

## Inspector 디버깅

repository root 기준:

```bash
npx @modelcontextprotocol/inspector uv --directory week5/assignment/template run study-mcp-server
```

Inspector에서 확인할 것:

- Tools: `get_week_outline`, `search_study_topics`
- Resources: `study://weeks`, `study://week/{week}`
- Prompts: `weekly_recap`
- Invocation: `get_week_outline`에 `{ "week": 5 }`를 넣었을 때 outline이 반환되는지 확인

## Agent 연결 예시

Codex CLI에 local stdio MCP server로 등록하는 예시:

```bash
codex mcp add study-mcp -- uv --directory /absolute/path/to/week5/assignment/template run study-mcp-server
codex mcp list
codex mcp get study-mcp
```

다른 client에 연결할 때도 핵심은 같습니다.

- command: `uv`
- args: `--directory`, `/absolute/path/to/week5/assignment/template`, `run`, `study-mcp-server`
- transport: stdio

## 최소 구현 체크리스트

1. 공식 Python MCP SDK 기반 `FastMCP` 서버 생성
2. tool 2개 이상 구현
3. resource 1개 이상 구현
4. prompt 1개 이상 구현
5. tool description과 인자 타입 명확화
6. 잘못된 입력에 대한 에러 처리
7. stdio로 실행 가능한 entrypoint 작성
8. Inspector 또는 Postman으로 discovery / invocation 확인
9. Codex / Claude Code / Gemini CLI / OpenCode / Goose / Cline 중 하나에 연결

## 추천 과제 아이디어

- `study-notes-mcp`
  스터디 자료 검색, 주차 요약, outline 반환
- `repo-context-mcp`
  git status, TODO, diff 요약
- `docs-search-mcp`
  특정 폴더 문서 검색과 본문 반환

## 제출물

- 코드 또는 repo
- tool / resource / prompt 목록
- agent 연결 config
- discovery / invocation transcript
- read/write 권한과 위험 요소 메모

## 포함된 샘플

- [pyproject.toml](./pyproject.toml)
- [src/study_mcp_server/main.py](./src/study_mcp_server/main.py)
- [src/study_mcp_server/study_logic.py](./src/study_mcp_server/study_logic.py)

이 샘플은 아래를 포함합니다.

- tool 2개
- resource 2개
- prompt 1개
- `mcp.run(transport="stdio")` 기반 stdio 실행 entrypoint
- `uv run study-mcp-server`로 바로 실행 가능한 script 설정
