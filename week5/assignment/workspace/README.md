# Week 5 MCP Assignment Workspace

이 디렉토리가 실제 과제 작업 위치입니다.

`../template`은 수업 중 설명과 데모를 위한 참고 예시입니다. 과제를 제출할 때는 이 `workspace` 안에서 직접 MCP server를 작성합니다.

현재 `src/week5_mcp_assignment/main.py`는 일부러 비워 두었습니다. `../template`의 코드를 그대로 복사하기보다, 본인 주제에 맞는 tool / resource / prompt를 직접 설계해서 채우세요.

서버 구현은 공식 Python SDK만 강제하지 않습니다. PrefectHQ FastMCP, FastAPI-MCP 같은 Python MCP framework를 써도 됩니다. 허용되는 선택지와 참고 링크는 [../README.md](../README.md)의 `구현 선택지`와 `참고 링크`를 확인하세요.

## 목표

- local stdio MCP server를 직접 만든다.
- tool 2개 이상, resource 1개 이상, prompt 1개 이상을 제공한다.
- Inspector 또는 Postman으로 discovery / invocation을 디버깅한다.
- Codex, Claude Code, Gemini CLI, OpenCode, Cline, goose 중 하나에 연결한다.
- 또는 PydanticAI, LangChain, OpenAI Agents SDK 같은 작은 agent를 직접 만들고 거기에 연결한다.
- 실제 client에서 MCP tool이 호출되는 transcript 또는 screenshot을 남긴다.

## 실행

repository root에서:

```bash
uv sync --project week5/assignment/workspace
uv run --project week5/assignment/workspace week5-mcp-server
```

`workspace` 디렉토리 안에서:

```bash
uv sync
uv run week5-mcp-server
```

stdio 서버는 터미널에서 직접 실행하면 입력을 기다리는 것처럼 보입니다. 정상입니다. 실제 동작 확인은 Inspector나 agent client에서 합니다.

아직 `main.py`가 비어 있으면 실행은 실패합니다. 먼저 `src/week5_mcp_assignment/main.py`에 MCP server를 구현한 뒤 실행하세요.

## 현재 workspace 절대경로 확인

agent나 Inspector 설정에는 상대경로보다 절대경로를 쓰는 편이 안전합니다.

아래 명령으로 본인 컴퓨터에서 실제 workspace 위치를 확인하세요.

```bash
cd week5/assignment/workspace
pwd
```

출력된 경로를 아래 명령의 `<WORKSPACE_ABSOLUTE_PATH>` 자리에 넣습니다. README에 적힌 예시 경로를 그대로 복사하지 마세요.

## Inspector 디버깅

repository root에서:

```bash
npx @modelcontextprotocol/inspector uv --directory week5/assignment/workspace run week5-mcp-server
```

절대경로를 사용하면:

```bash
npx @modelcontextprotocol/inspector uv --directory <WORKSPACE_ABSOLUTE_PATH> run week5-mcp-server
```

확인할 것:

- Tools에 본인이 만든 tool이 보이는가?
- Resources에 본인이 만든 URI가 보이는가?
- Prompts에 prompt template이 보이는가?
- tool invocation을 한 번 실행했을 때 예상한 값이 돌아오는가?

## Coding Agent 연결 예시

Codex CLI 예시:

```bash
codex mcp add week5-study -- uv --directory <WORKSPACE_ABSOLUTE_PATH> run week5-mcp-server
codex mcp list
codex mcp get week5-study
```

다른 client에서도 핵심 설정은 같습니다.

- command: `uv`
- args: `--directory`, `<WORKSPACE_ABSOLUTE_PATH>`, `run`, `week5-mcp-server`
- transport: stdio

## 수정 위치

- `src/week5_mcp_assignment/main.py`
  실제 MCP server를 작성할 파일입니다. 처음에는 빈 파일입니다.

## 제출 체크리스트

- tool 2개 이상
- resource 1개 이상
- prompt 1개 이상
- Inspector 또는 Postman discovery 결과
- 실제 agent/coding agent 연결 설정
- MCP tool invocation transcript 또는 screenshot
- 읽기/쓰기 권한과 위험 요소 메모
