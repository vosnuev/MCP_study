# Week 5 리서치 타깃 리스트
## Tool-Using AI Agents / Tool Calling / MCP 기준 정리

이 파일은 **코드베이스를 직접 파기 전에 먼저 확정해야 하는 리스트**만 모아둔 문서다.  
목적은 두 가지다.

1. 이번 주차에서 **문서 기반으로 비교할 프레임워크와 제품을 명확히 나누기**
2. 나중에 코드 클론/코드베이스 분석 단계에서 **어떤 저장소를 우선 파볼지 우선순위를 정하기**

---

## 0. 전제
이번 주차의 중심은 다음이다.

- broad한 의미의 context engineering 전체론이 아니라
- **tool-using AI agents를 만들 때**
  - 툴을 어떻게 제공하는가
  - tool calling 내부 구조가 어떻게 돌아가는가
  - MCP가 어느 레이어에 붙는가
  - 실제 coding agent 제품은 이를 어떻게 소비하는가
를 보는 것

즉, 이 리스트도 그 목적에 맞춰서 정리한다.

---

## 1. 용어 정리
이번 파일에서 쓰는 구분은 다음과 같다.

### A. Agent Development Framework
직접 LLM agent / tool-using agent를 만들기 위한 프레임워크.
- tool definition
- schema
- runtime loop
- session / memory
- MCP client attachment
같은 걸 코드 레벨에서 보기 좋은 대상.

### B. Finished Product / Coding Agent
이미 완성형으로 제공되는 CLI/IDE/desktop agent 제품.
- 실제 UX
- config
- permissions
- MCP server 연결 방식
- built-in tool + MCP tool 결합 방식
을 보기 좋은 대상.

### C. No-code / Low-code / Visual Workflow Builder
이번 주차의 핵심은 아니지만,
“코드 없이도 agentic workflow를 만들 수 있다”는 걸 짚기 위해 언급할 대상.

---

## 2. 확정해서 볼 Agent Development Framework 목록
아래는 이번 주차 기준으로 **메인 비교군**으로 잡아도 되는 프레임워크들이다.

| 프레임워크 | 이번 주차에서 보는 이유 | 문서 기준 핵심 포인트 |
|---|---|---|
| OpenAI Agents SDK | tool calling / handoff / session / MCP가 한 곳에 모여 있음 | function tools, hosted tools, agents as tools, MCP, approvals |
| PydanticAI | typed tool, message history, deferred tool, MCP client/server 구성이 선명함 | tool contract, history processors, defer loading, MCP transport |
| LangChain / LangGraph | agent loop / tools / middleware / MCP adapter를 비교하기 좋음 | create_agent, tools, middleware, context engineering, MCP adapters |
| AutoGen | AgentChat/Core/Extensions 층위가 분리되어 있어 비교용으로 좋음 | tools, code execution, event-driven core, MCP workbench |
| Claude Agent SDK | Claude Code와 같은 tool/runtime/mcp/permission 구조를 SDK로 노출 | built-in tools, MCP, permissions, sessions, subagents |
| Google ADK | prompts + tool calls + multi-agent + runtime + MCP toolset 흐름이 잘 보임 | LlmAgent, tools, runtime, MCP toolset, integrations |
| CrewAI | tools / agents / flows / MCP / apps / skills / knowledge 구분이 뚜렷함 | tools, agents, flows, agent capabilities |

> 메모: 대화 중 나온 `큐라이`는 이 문서에서는 **CrewAI**로 해석했다.  
> 만약 다른 프레임워크를 의미한 것이었다면 나중에 이름만 교체하면 된다.

---

## 3. 문서 비교만 하고, 코드 클론은 나중에 해도 되는 Finished Product 목록
아래는 “프레임워크 사용해서 agent를 만든다”와는 다른 층위의 **실제 제품 / coding agent 사례**다.

| 제품 | 왜 넣는가 | 이번 주차에서 보는 포인트 |
|---|---|---|
| Codex CLI | OpenAI 계열 coding agent의 현재 기준점 | config.toml, approvals, skills, MCP, CLI workflow |
| Claude Code | 권한/설정/MCP/productized agent loop 비교에 좋음 | permissions, settings scopes, MCP, subagents |
| OpenCode | open source coding agent로 config/skills/MCP 문서가 선명함 | mcp config, built-in tool + MCP tool 결합, skills |
| goose | extension 생태계와 MCP server 소비 사례가 매우 풍부함 | extensions = MCP servers, roots, sandboxing, subagents |
| Cline | MCP marketplace / add-configure workflow / approval UX가 잘 드러남 | config JSON, stdio/SSE/http, auto-approval |
| Gemini CLI | Google 쪽 terminal agent가 MCP를 어떻게 소비하는지 볼 수 있음 | mcp server config, tools/resources handling |
| OpenHands | 실제 agent product에서 MCP/skills/hook을 어떻게 엮는지 보기 좋음 | MCP, skills, repo customization, search via MCP |
| Hermes Agent | self-improving / skills-heavy open-source agent 사례 | skills, architecture, always-on agent product |
| OpenClaw | broader assistant product 사례 | gateway/product 관점의 agent platform, trust/security |

---

## 4. 코드 클론 우선순위
사용자가 직접 코드베이스를 파볼 때는 전부 한 번에 보기보다 우선순위를 나누는 게 좋다.

### 4-1. 1차 코드 클론 우선순위 (Python / 구조 이해용)
1. OpenAI Agents SDK  
2. PydanticAI  
3. LangChain  
4. AutoGen  
5. Claude Agent SDK (Python)  
6. Google ADK (Python)  
7. CrewAI  

### 4-2. 2차 코드 클론 우선순위 (Python product / 사례용)
1. OpenHands  
2. Hermes Agent  

### 4-3. 문서 중심 비교가 더 적합한 제품
1. Codex CLI  
2. Claude Code  
3. OpenCode  
4. goose  
5. Cline  
6. Gemini CLI  
7. OpenClaw  

이 그룹은 “직접 내부 코드 구조를 뜯는 것”보다
- config
- permissions
- MCP attachment
- product UX
- skill/plugin/extension surface
를 문서로 비교하는 편이 이번 주 목적에 더 맞다.

---

## 5. 보조 카테고리: no-code / low-code / visual builder
이번 주의 핵심은 아니지만, 첫 챕터 초반부에서 “방법론적으로는 다양한 선택지가 있다”는 맥락으로 언급하면 좋은 대상들이다.

| 도구 | 왜 언급하나 | 어떤 식으로 언급하면 좋나 |
|---|---|---|
| OpenAI Agent Builder | visual canvas 기반 multi-step workflow builder | “코드 없이도 workflow를 시각적으로 조립할 수 있다” |
| ChatGPT GPT Builder / Workspace Agents | end-user 친화적인 builder/product surface | “간단한 반복 업무는 제품 레벨 builder로도 가능하다” |
| n8n AI Workflow Builder | workflow automation + AI node + visual build | “단순 자동화/업무 워크플로우는 low-code가 더 효율적일 수 있다” |
| AutoGen Studio | low-code UI로 agent prototype 가능 | “프로그래밍 프레임워크 위에 얹힌 prototyping UI” |

### 이 카테고리를 넣는 이유
이번 주는 코드 중심으로 진행하되,
다음 메시지를 한 번은 주고 넘어가는 게 좋다.

- 모든 걸 코드로 해야 하는 것은 아니다.
- 단순하고 반복적인 워크플로우는 no-code/low-code builder가 더 낫기도 하다.
- 하지만 세밀한 커스터마이제이션, 비용/성능 튜닝, 내부 구조 이해는 프레임워크 쪽이 유리하다.

---

## 6. 이번 주 문서 리서치 기준 핵심 질문
프레임워크/제품을 볼 때는 API 튜토리얼처럼 보지 말고,
아래 질문으로 통일해서 비교하는 게 좋다.

1. 툴은 어떻게 정의되는가?
2. tool schema / metadata는 어디서 만들어지는가?
3. tool registry 또는 toolset abstraction은 어떤 형태인가?
4. model call 직전에 tool 정보는 어떻게 주입되는가?
5. model output의 tool invocation은 어디서 파싱되는가?
6. validation / permission / approval은 어디서 처리되는가?
7. 실제 execution(dispatch)는 어느 레이어가 맡는가?
8. 결과는 어떤 형태로 다시 context / history에 들어가는가?
9. MCP를 붙일 수 있다면 어떤 방식으로 붙는가?
10. built-in tool / custom tool / MCP tool / skills는 어떻게 구분되는가?

---

## 7. 공식 문서 기준 추천 출발점
아래는 이번 리스트를 뒷받침하는 **첫 번째로 열어볼 문서**들이다.

### Framework
- OpenAI Agents SDK: Agents / Tools / MCP
- PydanticAI: Tools / Message History / MCP Client / Deferred Tools
- LangChain: Agents / Tools / Context Engineering / MCP
- AutoGen: Core / Tools / Extensions
- Claude Agent SDK: Overview / Permissions / MCP / Sessions
- Google ADK: Get Started / Tools / Runtime / MCP Toolset
- CrewAI: Agents / Tools / Flows

### Product
- Codex CLI: CLI / Config / Skills / MCP
- Claude Code: Overview / Settings / Permissions / MCP / Subagents
- OpenCode: Intro / Tools / Skills / MCP servers / Config
- goose: Quickstart / Using extensions / MCP servers
- Cline: Home / MCP Overview / Adding & Configuring / Remote server
- Gemini CLI: MCP server guide
- OpenHands: Introduction / MCP / Skills / Hooks
- Hermes Agent: Docs / Architecture / Skills
- OpenClaw: Intro / Getting Started / Blog / Trust

### No-code / low-code
- OpenAI Agent Builder
- ChatGPT GPT Builder
- n8n AI Workflow Builder
- AutoGen Studio

---

## 8. 이 파일의 역할
이 문서는 **리스트만 확정하는 문서**다.  
각 항목을 실제로 어떻게 다룰지는 다음 4개 챕터 문서와 랩 PRD 문서에서 이어진다.

## 9. 공식 URL 모음
### Agent Development Framework
- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- OpenAI Agents SDK - Tools: https://openai.github.io/openai-agents-python/tools/
- OpenAI Agents SDK - MCP: https://openai.github.io/openai-agents-python/mcp/
- PydanticAI Overview: https://pydantic.dev/docs/ai/overview/
- PydanticAI Tools: https://pydantic.dev/docs/ai/tools-toolsets/tools/
- PydanticAI Message History: https://pydantic.dev/docs/ai/core-concepts/message-history/
- PydanticAI MCP Client: https://pydantic.dev/docs/ai/mcp/client/
- LangChain Agents: https://docs.langchain.com/oss/python/langchain/agents
- LangChain Tools: https://docs.langchain.com/oss/python/langchain/tools
- LangChain MCP: https://docs.langchain.com/oss/python/langchain/mcp
- AutoGen Overview: https://microsoft.github.io/autogen/stable/
- AutoGen Tools: https://microsoft.github.io/autogen/stable//user-guide/core-user-guide/components/tools.html
- Claude Agent SDK Overview: https://code.claude.com/docs/en/agent-sdk/overview
- Claude Agent SDK Permissions: https://code.claude.com/docs/en/agent-sdk/permissions
- Google ADK: https://adk.dev/
- Google ADK Get Started: https://adk.dev/get-started/
- Google ADK MCP: https://adk.dev/mcp/
- CrewAI Docs: https://docs.crewai.com/
- CrewAI Tools: https://docs.crewai.com/en/concepts/tools

### Finished Product / Coding Agent
- Codex CLI: https://developers.openai.com/codex/cli
- Codex MCP: https://developers.openai.com/codex/mcp
- Codex Skills: https://developers.openai.com/codex/skills
- Claude Code Overview: https://code.claude.com/docs/en/overview
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- Claude Code Settings: https://code.claude.com/docs/en/settings
- Claude Code Permissions: https://code.claude.com/docs/en/permissions
- OpenCode Intro: https://opencode.ai/docs/
- OpenCode MCP Servers: https://opencode.ai/docs/mcp-servers/
- OpenCode Skills: https://opencode.ai/docs/skills/
- goose Docs: https://goose-docs.ai/
- goose Using Extensions: https://goose-docs.ai/docs/getting-started/using-extensions/
- Cline Docs: https://docs.cline.bot/home
- Cline MCP Overview: https://docs.cline.bot/mcp/mcp-overview
- Gemini CLI MCP guide: https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md
- OpenHands Intro: https://docs.openhands.dev/overview/introduction
- OpenHands search via MCP example: https://docs.openhands.dev/openhands/usage/advanced/search-engine-setup
- Hermes Agent Docs: https://hermes-agent.nousresearch.com/docs/
- OpenClaw Docs: https://docs.openclaw.ai/

### No-code / Low-code
- OpenAI Agent Builder: https://developers.openai.com/api/docs/guides/agent-builder
- ChatGPT GPT Builder: https://help.openai.com/en/articles/8554397-creating-and-editing-gpts
- ChatGPT Workspace Agents: https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business
- n8n AI Workflow Builder: https://docs.n8n.io/advanced-ai/ai-workflow-builder/
- AutoGen Studio: https://microsoft.github.io/autogen/dev//user-guide/autogenstudio-user-guide/index.html
