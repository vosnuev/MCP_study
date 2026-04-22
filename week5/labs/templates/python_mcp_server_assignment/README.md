# Python MCP Server Assignment Template

이번 템플릿은 Week 5 과제를 설계하기 위한 최소 뼈대입니다.

## 목표

- `uv` 기반 Python 프로젝트로 시작한다.
- 공식 Python MCP SDK를 사용한다.
- local stdio MCP server를 만든다.
- tools와 resources를 최소 요구사항으로 포함한다.

## 권장 시작 명령

공식 Python SDK 기준으로는 `mcp[cli]`를 dependency에 추가하는 흐름이 가장 자연스럽습니다.

```bash
uv init my-study-mcp
cd my-study-mcp
uv add "mcp[cli]"
```

## 권장 파일 구조

```text
my-study-mcp
├── pyproject.toml
├── README.md
├── src
│   └── my_study_mcp
│       ├── __init__.py
│       └── server.py
└── .env.example
```

이 디렉토리 안에는 위 구조를 바로 따라한 **샘플 템플릿 파일**도 같이 넣어 두었습니다.

## 최소 구현 체크리스트

1. `FastMCP` 서버 생성
2. tool 2개 이상 구현
3. resource 1개 이상 구현
4. tool description과 인자 타입 명확화
5. 잘못된 입력에 대한 에러 처리
6. stdio로 실행 가능한 entrypoint 작성
7. Codex / Claude Code / OpenCode / Goose / Cline 중 하나에 연결

## 추천 과제 아이디어

- `study-notes-mcp`
  스터디 자료 검색, 주차 요약, outline 반환
- `repo-context-mcp`
  git status, TODO, diff 요약
- `docs-search-mcp`
  특정 폴더 문서 검색과 본문 반환

## 제출물

- 코드 또는 repo
- tool / resource 목록
- agent 연결 config
- discovery / invocation transcript
- read/write 권한과 위험 요소 메모

## 포함된 샘플

- [pyproject.toml](./pyproject.toml)
- [src/study_mcp_server/server.py](./src/study_mcp_server/server.py)

이 샘플은 아래를 포함합니다.

- tool 2개
- resource 2개
- `mcp.run()` 기반 stdio 실행 entrypoint
- `uv run study-mcp-server`로 바로 실행 가능한 script 설정
