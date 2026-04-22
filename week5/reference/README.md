# Week 5 Reference Codebases

이 디렉토리는 Week 5에서 실제 OSS 코드베이스를 받아 뜯어보는 작업 공간입니다.

## 사용 원칙

- 이 디렉토리 아래에 clone한 코드베이스는 `.gitignore`로 커밋되지 않게 처리합니다.
- README만 버전 관리에 남기고, 실제 clone 결과물은 로컬 참고용으로만 둡니다.
- 한 번에 너무 많은 repo를 보지 말고, 이번 주 질문에 직접 답하는 repo만 1차 대상으로 잡습니다.

## 추천 구조

```text
week5/reference
├── README.md
├── frameworks
│   ├── openai-agents-python
│   ├── pydantic-ai
│   └── langgraph
└── coding-agents
    ├── codex
    ├── claude-code-notes
    ├── opencode
    ├── goose
    └── cline
```

## 1차 분석 대상

### Python framework

- OpenAI Agents SDK
  공식 repo: [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
  왜 보나: function tool, MCP tool, session, tracing, hosted tool이 한 프레임 안에서 이어집니다.
- PydanticAI
  공식 repo: [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)
  공식 docs: [PydanticAI](https://ai.pydantic.dev/)
  왜 보나: typed tool, validation, deferred tools, approval 흐름이 선명합니다.
- LangGraph
  공식 repo: [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
  공식 docs: [LangGraph Python](https://docs.langchain.com/oss/python/langgraph/)
  왜 보나: tool calling 자체보다 agent loop, state, persistence, HITL을 어디에 두는지 보기 좋습니다.

### Coding agent / MCP-native tooling

- Codex
  공식 docs: [Codex MCP docs](https://platform.openai.com/docs/docs-mcp)
  왜 보나: project/user config, MCP server registration, AGENTS.md, sandbox/approval 층을 같이 볼 수 있습니다.
- Claude Code
  공식 docs: [Claude Code MCP](https://code.claude.com/docs/en/mcp)
  관련 docs: [Permissions](https://code.claude.com/docs/en/permissions), [Configuration](https://code.claude.com/docs/en/configuration)
  왜 보나: permission과 sandboxing을 tool layer와 분리해서 보기 좋습니다.
- OpenCode
  공식 docs: [Config](https://opencode.ai/docs/config/), [MCP servers](https://opencode.ai/docs/mcp-servers)
  왜 보나: config 파일, instructions, permissions, MCP merge 방식을 읽기 좋게 드러냅니다.
- Goose
  공식 docs: [Using Extensions](https://block.github.io/goose/docs/getting-started/using-extensions), [Config Files](https://block.github.io/goose/docs/guides/config-files/)
  왜 보나: extension이라는 제품 언어로 MCP를 어떻게 포장하는지 비교할 수 있습니다.
- Cline
  공식 repo: [cline/cline](https://github.com/cline/cline)
  관련 docs: [Adding & Configuring Servers](https://docs.cline.bot/mcp/adding-and-configuring-servers), [MCP Server Development Protocol](https://docs.cline.bot/mcp/mcp-server-development-protocol)
  왜 보나: editor-native agent에서 MCP marketplace와 install flow가 어떻게 붙는지 보기 좋습니다.

## 이번 주 질문에 맞춘 읽기 체크리스트

각 코드베이스는 아래 질문만 먼저 답하면 됩니다.

1. tool schema는 어디서 만들어지는가?
2. tool registry는 어디에 있는가?
3. model output의 tool call은 어떤 타입/객체로 표현되는가?
4. parsing과 validation은 어디서 일어나는가?
5. 실제 execution dispatcher는 어디인가?
6. tool result는 어떤 형태로 message history나 context에 다시 들어가는가?
7. approval / permission / sandbox는 어느 층에서 처리되는가?
8. MCP server는 어디에 등록되고, built-in tool과 어떻게 합쳐지는가?

## 권장 clone 후보

```bash
git clone https://github.com/openai/openai-agents-python week5/reference/frameworks/openai-agents-python
git clone https://github.com/pydantic/pydantic-ai week5/reference/frameworks/pydantic-ai
git clone https://github.com/langchain-ai/langgraph week5/reference/frameworks/langgraph
git clone https://github.com/opencode-ai/opencode week5/reference/coding-agents/opencode
git clone https://github.com/aaif-goose/goose week5/reference/coding-agents/goose
git clone https://github.com/cline/cline week5/reference/coding-agents/cline
```

## 메모

- Codex와 Claude Code는 일부가 공식 제품 문서 중심이므로, repo 해부보다 docs + local config 관찰 비중이 큽니다.
- 1차 발표에서는 framework 3개 + coding agent 3~4개 정도만 잡는 편이 적절합니다.
- 너무 많은 제품을 나열하는 것보다, 같은 lifecycle을 서로 다른 설계로 어떻게 풀었는지를 비교하는 편이 훨씬 좋습니다.
