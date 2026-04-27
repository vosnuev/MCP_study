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
│   ├── langchain
│   ├── langgraph
│   ├── autogen
│   ├── claude-agent-sdk-python
│   ├── adk-python
│   └── crewai
└── agents
    ├── codex
    ├── opencode
    ├── goose
    └── cline
```

## 현재 로컬 분석 대상

### frameworks

- `openai-agents-python`
- `pydantic-ai`
- `langchain`
- `langgraph`
- `autogen`
- `claude-agent-sdk-python`
- `adk-python`
- `crewai`

### agents

- `codex`
- `opencode`
- `goose`
- `cline`
- `gemini-cli`
- `openhands`
- `hermes-agent`
- `openclaw`

## 1차 분석 대상

### Python framework

- OpenAI Agents SDK
  공식 repo: [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
  왜 보나: function tool, MCP tool, session, tracing, hosted tool이 한 프레임 안에서 이어집니다.
- PydanticAI
  공식 repo: [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)
  공식 docs: [PydanticAI](https://ai.pydantic.dev/)
  왜 보나: typed tool, validation, deferred tools, approval 흐름이 선명합니다.
- LangChain
  공식 repo: [langchain-ai/langchain](https://github.com/langchain-ai/langchain)
  공식 docs: [LangChain Agents](https://docs.langchain.com/oss/python/langchain/agents)
  왜 보나: tool calling을 상위 DX에서 먼저 보여주고, agent abstraction과 integration surface를 비교하기 좋습니다.
- LangGraph
  공식 repo: [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
  공식 docs: [LangGraph Python](https://docs.langchain.com/oss/python/langgraph/)
  왜 보나: tool calling 자체보다 agent loop, state, persistence, HITL을 어디에 두는지 보기 좋습니다.
- AutoGen
  공식 repo: [microsoft/autogen](https://github.com/microsoft/autogen)
  공식 docs: [AutoGen](https://microsoft.github.io/autogen/stable/)
  왜 보나: AgentChat/Core/Extensions 층위가 분리되어 있어 runtime 구조 비교용으로 좋습니다.
- Claude Agent SDK
  공식 repo: [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python)
  공식 docs: [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)
  왜 보나: Claude Code와 연결되는 SDK 층에서 tool, MCP, permissions를 같이 보기 좋습니다.
- Google ADK
  공식 repo: [google/adk-python](https://github.com/google/adk-python)
  공식 docs: [ADK](https://adk.dev/)
  왜 보나: prompts + tools + runtime + MCP toolset 흐름을 한 프레임에서 비교하기 좋습니다.
- CrewAI
  공식 repo: [crewaiinc/crewai](https://github.com/crewaiinc/crewai)
  공식 docs: [CrewAI Docs](https://docs.crewai.com/)
  왜 보나: tools, agents, flows, capabilities를 구분하는 방식이 뚜렷합니다.

### Agent product / coding agent

- Codex
  공식 repo: [openai/codex](https://github.com/openai/codex)
  공식 docs: [Codex MCP docs](https://platform.openai.com/docs/docs-mcp)
  왜 보나: config, AGENTS.md, MCP registration, sandbox/approval 층을 같이 볼 수 있습니다.
- OpenCode
  공식 repo: [opencode-ai/opencode](https://github.com/opencode-ai/opencode)
  공식 docs: [Config](https://opencode.ai/docs/config/), [MCP servers](https://opencode.ai/docs/mcp-servers)
  왜 보나: config 파일, instructions, permissions, MCP merge 방식을 읽기 좋게 드러냅니다.
- Goose
  공식 repo: [aaif-goose/goose](https://github.com/aaif-goose/goose)
  공식 docs: [Using Extensions](https://goose-docs.ai/docs/getting-started/using-extensions/)
  왜 보나: extension이라는 제품 언어로 MCP를 어떻게 포장하는지 비교할 수 있습니다.
- Cline
  공식 repo: [cline/cline](https://github.com/cline/cline)
  관련 docs: [Adding & Configuring Servers](https://docs.cline.bot/mcp/adding-and-configuring-servers), [MCP Server Development Protocol](https://docs.cline.bot/mcp/mcp-server-development-protocol)
  왜 보나: editor-native agent에서 MCP marketplace와 install flow가 어떻게 붙는지 보기 좋습니다.
- Gemini CLI
  공식 repo: [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)
  왜 보나: terminal agent가 MCP server를 어떻게 소비하는지 Google 쪽 사례로 보기 좋습니다.
- OpenHands
  공식 repo: [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)
  왜 보나: 실제 agent product에서 MCP, hooks, customization을 어떻게 엮는지 비교하기 좋습니다.
- Hermes Agent
  공식 repo: [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
  왜 보나: skills-heavy / persistent agent product 사례로 넣기 좋습니다.
- OpenClaw
  공식 repo: [openclaw/openclaw](https://github.com/openclaw/openclaw)
  왜 보나: broader assistant product와 security/trust surface를 보는 사례로 좋습니다.
- Claude Code
  공식 docs: [Claude Code MCP](https://code.claude.com/docs/en/mcp)
  관련 docs: [Permissions](https://code.claude.com/docs/en/permissions), [Settings](https://code.claude.com/docs/en/settings)
  왜 보나: product 문서 비교군으로는 중요하지만, 현재는 공개 product repo보다 docs 중심 관찰이 더 적합합니다.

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

## 현재 로컬 clone 기준 경로

```bash
git clone https://github.com/openai/openai-agents-python week5/reference/frameworks/openai-agents-python
git clone https://github.com/pydantic/pydantic-ai week5/reference/frameworks/pydantic-ai
git clone https://github.com/langchain-ai/langchain week5/reference/frameworks/langchain
git clone https://github.com/langchain-ai/langgraph week5/reference/frameworks/langgraph
git clone https://github.com/microsoft/autogen week5/reference/frameworks/autogen
git clone https://github.com/anthropics/claude-agent-sdk-python week5/reference/frameworks/claude-agent-sdk-python
git clone https://github.com/google/adk-python week5/reference/frameworks/adk-python
git clone https://github.com/crewaiinc/crewai week5/reference/frameworks/crewai

git clone https://github.com/openai/codex week5/reference/agents/codex
git clone https://github.com/opencode-ai/opencode week5/reference/agents/opencode
git clone https://github.com/aaif-goose/goose week5/reference/agents/goose
git clone https://github.com/cline/cline week5/reference/agents/cline
git clone https://github.com/google-gemini/gemini-cli week5/reference/agents/gemini-cli
git clone https://github.com/OpenHands/OpenHands week5/reference/agents/openhands
git clone https://github.com/NousResearch/hermes-agent week5/reference/agents/hermes-agent
git clone https://github.com/openclaw/openclaw week5/reference/agents/openclaw
```

## 메모

- Claude Code는 docs 중심 비교 대상이고, 현재 로컬 clone 세트에는 포함하지 않았습니다.
- 1차 발표에서는 framework 3~4개 + agent product 3~4개 정도만 메인으로 잡는 편이 적절합니다.
- 너무 많은 제품을 나열하는 것보다, 같은 lifecycle을 서로 다른 설계로 어떻게 풀었는지를 비교하는 편이 훨씬 좋습니다.
