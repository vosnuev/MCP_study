# Week 5 Labs

Week 5 실습은 **lab 1개 + 과제 1개**로 분리하는 것이 가장 좋습니다.

## 이번 주 실습 구성

### Lab 1. Framework 없이 tool runtime 직접 만들기

목표:

- framework가 해 주는 일을 직접 손으로 구현해 본다.
- `tool schema -> model output -> parse -> validate -> execute -> result reinjection` 흐름을 몸으로 이해한다.

권장 범위:

- tool 2개 정도
- fake model output 또는 structured response mock
- validation failure 1개
- tool result를 conversation state에 다시 넣는 루프 1회

### Homework. Python stdio MCP server 만들고 coding agent에 붙이기

목표:

- 공식 Python MCP SDK를 사용해서 local stdio server를 만든다.
- tools와 resources를 모두 만들어 본다.
- 실제 coding agent에서 discovery와 invocation이 일어나는 것을 보여준다.

최소 요구사항:

- tool 최소 2개
- resource 최소 1개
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
├── data
│   └── README.md
├── notebooks
│   └── README.md
└── templates
    └── python_mcp_server_assignment
        └── README.md
```

## 빠른 시작

```bash
uv sync --project week5/labs
cp week5/labs/.env.example week5/labs/.env
uv run --project week5/labs jupyter lab
```

## 메모

- notebook은 Lab 1용으로 먼저 채우는 편이 좋습니다.
- MCP server 과제는 notebook보다 별도 template 디렉토리 안내로 두는 편이 낫습니다.
- 이번 주의 핵심은 “프레임워크 사용법”이 아니라 “프레임워크가 대신 해 주는 런타임 작업을 이해하는 것”입니다.
