# Week 5 Labs

Week 5 실습은 `prd/` 아래의 4개 PRD를 기준으로 구성합니다.

큰 흐름은 아래 순서입니다.

1. framework 바깥쪽 DX를 먼저 본다.
2. framework 없이 tool calling runtime loop를 직접 구현한다.
3. Python stdio MCP server를 만들고 Inspector/Postman으로 디버깅한다.
4. 만든 MCP server를 framework 또는 coding agent product에 붙인다.

## 이번 주 실습 구성

### Lab 1. LangChain + OpenRouter minimal tool-using agent

목표:

- tool을 framework에 붙이는 바깥 인터페이스를 먼저 본다.
- OpenRouter 모델과 LangChain agent를 연결한다.
- natural language request가 tool usage로 이어질 수 있음을 확인한다.

노트북:

- [notebooks/01_langchain_openrouter_tool_agent.ipynb](./notebooks/01_langchain_openrouter_tool_agent.ipynb)

### Lab 2. Framework 없이 minimal tool calling runtime 만들기

목표:

- `tool schema -> model output -> parse -> validate -> execute -> result reinjection` 흐름을 직접 구현한다.
- framework가 감싸는 runtime loop의 내부 구조를 눈으로 따라간다.
- validation failure를 교육적으로 확인한다.

노트북:

- [notebooks/02_minimal_tool_calling_runtime.ipynb](./notebooks/02_minimal_tool_calling_runtime.ipynb)

### Lab 3. Python stdio MCP server 만들고 디버깅하기

목표:

- 공식 Python MCP SDK 기반 local stdio MCP server 구조를 본다.
- tools, resources, prompts capability가 discovery되는 방식을 확인한다.
- Inspector/Postman으로 서버를 테스트하는 흐름을 익힌다.

노트북:

- [notebooks/03_python_stdio_mcp_server_debugging.ipynb](./notebooks/03_python_stdio_mcp_server_debugging.ipynb)

템플릿:

- [../assignment/template](../assignment/template)

### Lab 4. MCP server를 agent 또는 coding agent에 붙이기

목표:

- framework attach와 product attach의 차이를 비교한다.
- PydanticAI 같은 framework client와 Codex CLI 같은 product config 흐름을 나란히 본다.
- tool discovery / invocation transcript를 과제 제출물로 연결한다.

노트북:

- [notebooks/04_attach_mcp_to_agent_or_coding_agent.ipynb](./notebooks/04_attach_mcp_to_agent_or_coding_agent.ipynb)

## 과제

Week 5 과제는 [../assignment](../assignment) 아래로 분리했습니다.

최소 요구사항:

- tool 최소 2개
- resource 최소 1개
- prompt 최소 1개
- 명확한 schema
- 에러 처리
- coding agent 연결 transcript 또는 screenshot

## 현재 구조

```text
week5/labs
├── README.md
├── pyproject.toml
├── lab_utils.py
├── .env.example
├── .python-version
├── uv.lock
├── notebooks
│   ├── README.md
│   ├── 01_langchain_openrouter_tool_agent.ipynb
│   ├── 02_minimal_tool_calling_runtime.ipynb
│   ├── 03_python_stdio_mcp_server_debugging.ipynb
│   └── 04_attach_mcp_to_agent_or_coding_agent.ipynb
└── prd
    ├── week5_lab1_prd_langchain_openrouter_tool_agent.md
    ├── week5_lab2_prd_minimal_tool_calling_runtime.md
    ├── week5_lab3_prd_build_and_debug_python_stdio_mcp_server.md
    └── week5_lab4_prd_attach_mcp_to_agent_or_coding_agent.md
```

## 빠른 시작

```bash
uv sync --project week5/labs
cp week5/labs/.env.example week5/labs/.env
uv run --project week5/labs jupyter lab
```

## 메모

- Lab 1은 API key가 있으면 live OpenRouter call을 실행하고, 없으면 mock trace로 흐름을 봅니다.
- Lab 2는 framework/SDK 없이 Python 표준 라이브러리 HTTP 호출로 OpenRouter live model을 붙이고, key가 없으면 live 호출 셀만 skip합니다.
- Lab 3~4는 [../assignment/template](../assignment/template)을 공통 MCP server 산출물로 사용합니다.
- 실제 과제 작업은 [../assignment/workspace](../assignment/workspace)에서 진행합니다.
- 이번 주의 핵심은 “프레임워크 사용법” 자체가 아니라 “프레임워크와 protocol/product가 runtime 작업을 어디까지 대신하는가”를 이해하는 것입니다.
