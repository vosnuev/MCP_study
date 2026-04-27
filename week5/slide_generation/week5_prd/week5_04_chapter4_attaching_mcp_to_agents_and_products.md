# Week 5 - Chapter 4
## 그러면 이 MCP를 실제 agent / product에는 어떻게 붙이는가

이 챕터의 목적은 챕터 3에서 이해한 MCP를
**실제 프레임워크와 실제 coding agent 제품에 꽂는 방법**으로 연결하는 것이다.

즉 질문은 이것이다.

> **MCP server가 있다고 해서 끝이 아니라,  
> agent framework/product 안에서 그 server가 어느 레이어에 붙고, 어떤 정보가 어디로 들어가는가?**

---

## 0. 이 챕터의 역할
3챕터가 protocol / lifecycle / capability 설명이었다면,  
4챕터는 **integration layer 설명**이다.

- 프레임워크 안에서는 MCP client가 어디 있는가
- config에는 무엇을 써야 하는가
- discovered tools는 tool registry에 어떻게 들어가는가
- model context에는 어떤 정보만 보이는가
- product UX에서는 built-in tool과 어떤 식으로 합쳐지는가

---

## 1. 가장 먼저 보여줄 공통 구조
프레임워크가 달라도 MCP를 붙이면 보통 아래 흐름으로 생각할 수 있다.

```mermaid
flowchart LR
    User --> Host[Agent Framework or Product]
    Host --> MCPClient[MCP Client Layer]
    MCPClient --> MCPServer[MCP Server]
    MCPServer --> External[External Tools / Docs / API / DB]

    Host --> Registry[Tool Registry / Toolset]
    Registry --> Model[LLM]
    Model --> Host
```

### 포인트
- MCP client는 보통 **host/runtime 내부**에 존재
- MCP server가 advertising한 tool/resource/prompt는  
  host 쪽 tool registry 또는 toolset abstraction에 반영됨
- model은 직접 server를 아는 게 아니라  
  host가 정리해 준 tool surface만 봄

---

## 2. 프레임워크 안에 MCP가 붙는 방식
이번 주 수업에서는 아래 정도로 정리하면 충분하다.

---

### 2-1. OpenAI Agents SDK
#### 문서상 관찰 포인트
- Agent 객체에 `mcp_servers`와 `mcp_config`가 존재
- Python SDK는 여러 MCP transport를 이해한다
- function tools, hosted tools, MCP-backed tools가 하나의 agent surface 안에 공존한다

#### 수업에서 설명할 방식
- “OpenAI Agents SDK는 MCP를 별도 외부 개념이 아니라 agent tool surface의 한 축으로 받아들인다”
- 즉 MCP server도 결국 agent가 볼 tool source 중 하나로 들어간다

#### 보여주기 좋은 포인트
- local stdio 서버
- remote server
- tool prep / strict schema conversion / failure formatting 같은 config 관점

---

### 2-2. PydanticAI
#### 문서상 관찰 포인트
- `MCPServerStreamableHTTP`, `MCPServerSSE`, `MCPServerStdio` 같은 client abstraction이 있다
- 각각이 **toolset** 으로 agent에 등록된다
- `async with agent` 또는 `async with server`로 연결/프로세스 lifecycle을 관리한다

#### 수업에서 설명할 방식
- “MCP server가 PydanticAI 안에서는 toolset으로 승격된다”
- stdio면 subprocess lifecycle까지 함께 관리
- discovered tools / instructions / capabilities가 client object를 통해 노출된다

#### 보여주기 좋은 포인트
- 가장 MCP-friendly한 Python framework 중 하나라는 감각
- chapter 3에서 본 lifecycle이 실제 client object에 어떻게 녹아드는지

---

### 2-3. LangChain / LangGraph
#### 문서상 관찰 포인트
- `langchain-mcp-adapters`
- `MultiServerMCPClient`
- `client.get_tools()`
- LangChain `create_agent(...)`에 MCP-derived tools를 넣는 구조
- stateful/stateless session 관점도 문서에 존재

#### 수업에서 설명할 방식
- LangChain은 MCP를 **adapter layer** 로 받아들인다
- MCP server에서 발견한 tools를 LangChain tool abstraction으로 끌어온 뒤 agent에 넣는 구조

#### 보여주기 좋은 포인트
- “MCP는 protocol, LangChain은 tool abstraction”이라는 층위 구분
- 여러 MCP server를 하나의 agent tool surface로 합치는 그림

---

### 2-4. AutoGen
#### 문서상 관찰 포인트
- Extensions 쪽에 MCP workbench가 존재
- tools / executors / code execution / distributed runtime과 함께 배치됨

#### 수업에서 설명할 방식
- AutoGen은 MCP를 전체 tool/executor ecosystem의 일부로 붙인다
- MCP server는 별도 외부 capability source로 연결되며, AgentChat/Core 구조 위에 얹힌다

#### 보여주기 좋은 포인트
- event-driven / executor-heavy 구조와 MCP의 결합

---

### 2-5. Claude Agent SDK
#### 문서상 관찰 포인트
- built-in tools, hooks, subagents, MCP, permissions, sessions를 SDK로 제공
- Claude Code와 거의 같은 agent loop / tool surface를 SDK에서 재사용

#### 수업에서 설명할 방식
- “Claude Agent SDK는 Claude Code product surface를 library로 가져온 것”이라고 설명하면 쉽다
- MCP는 permission-aware runtime 안의 tool 확장 방식으로 들어간다

#### 보여주기 좋은 포인트
- MCP + permissions + sessions를 같이 봐야 한다는 점
- product와 framework가 자연스럽게 연결됨

---

### 2-6. Google ADK
#### 문서상 관찰 포인트
- MCP 전용 문서가 존재
- `MCPToolset` 류 abstraction이 존재
- integrations에서 MCP-backed services가 매우 많이 노출된다

#### 수업에서 설명할 방식
- ADK는 MCP를 toolset/connector 형태로 적극적으로 끌어안는다
- agent에 외부 capability를 붙이는 표준 connector 경로로 MCP를 밀고 있음

#### 보여주기 좋은 포인트
- “tool calls → runtime → integrations → registry” 흐름이 큰 제품 생태계와 연결됨

---

### 2-7. CrewAI
#### 문서상 관찰 포인트
- tools는 MCPs, apps, skills, knowledge와 나란히 위치
- MCP를 단순 tool 목록과 구분해서 설명한다

#### 수업에서 설명할 방식
- CrewAI는 agent capability를 층위별로 구분해서 보여주기 좋다
- MCP는 remote tool server / external capability source라는 식으로 붙는다

#### 보여주기 좋은 포인트
- tool / skill / MCP / knowledge를 같은 의미로 쓰지 않는다는 점

---

## 3. 실제 coding agent / product에서 MCP가 붙는 방식
여기서는 “프레임워크 만들기”가 아니라 **이미 존재하는 제품이 MCP를 어떻게 소비하는가**를 본다.

---

### 3-1. Codex CLI
#### 문서상 포인트
- Codex는 CLI와 IDE extension 모두에서 MCP server를 지원
- config / approvals / sandbox / skills / plugins와 함께 이해해야 한다
- Codex CLI 자체를 MCP server로 노출해서 Agents SDK와 엮는 가이드도 존재

#### 수업에서 볼 질문
- Codex는 MCP를 config 레이어에서 어떻게 연결하는가?
- skills / plugins / MCP servers는 어떻게 다른가?
- approval/sandbox와 함께 볼 때 어떤 의미가 생기는가?

---

### 3-2. Claude Code
#### 문서상 포인트
- settings scope가 존재
- permissions가 product UX에서 중요하게 드러남
- MCP 연결이 별도 문서로 분리되어 있음
- subagents와 permissions를 같이 봐야 함

#### 수업에서 볼 질문
- built-in tool과 MCP tool은 product UX에서 어떻게 섞이는가?
- 왜 Claude Code는 MCP를 permissions와 함께 설명하는가?
- 설정 범위(local/project/user/global)는 왜 중요한가?

---

### 3-3. OpenCode
#### 문서상 포인트
- config 안에 `mcp` 섹션이 존재
- local/remote MCP를 모두 지원
- MCP tools가 built-in tools alongside 노출된다고 명시
- skills도 on-demand loading 구조를 가진다

#### 수업에서 볼 질문
- OpenCode는 context budget 문제를 문서에서 직접 어떻게 경고하는가?
- skills와 MCP를 product 차원에서 어떻게 병행하는가?

---

### 3-4. goose
#### 문서상 포인트
- extension이라는 product language로 MCP server를 소비
- roots-aware extension, sandboxing, subagents, MCP apps까지 보임
- custom extension 만들기 튜토리얼이 있어 MCP server build + attach 예시로 좋음

#### 수업에서 볼 질문
- goose에서 extension은 사실상 어떤 MCP layer를 감싼 것인가?
- product UX에서는 MCP를 얼마나 친숙하게 포장하는가?

---

### 3-5. Cline
#### 문서상 포인트
- MCP Marketplace
- repo URL만 주면 Cline이 server를 clone/build/configure 해주는 흐름
- stdio / SSE / remote HTTP config 예시가 매우 명확함
- explicit approval UX가 분명함

#### 수업에서 볼 질문
- product가 MCP onboarding friction을 어떻게 줄이는가?
- “server를 직접 build/configure”하는 행위를 agent가 도와주는 사례로 볼 수 있는가?

---

### 3-6. Gemini CLI
#### 문서상 포인트
- MCP server guide가 별도 존재
- tools뿐 아니라 resources도 언급
- MCP server가 Gemini model과 local/service 사이 bridge라고 설명

#### 수업에서 볼 질문
- Google 쪽 terminal product는 MCP를 어떤 단어로 소개하는가?
- resources 지원 언급이 product docs에 어떻게 드러나는가?

---

### 3-7. OpenHands / Hermes / OpenClaw
이 셋은 coding agent라기보다 더 넓은 product/platform 사례로 넣는 편이 좋다.

#### OpenHands
- product docs에 MCP / Skills / Hooks / Repo customization이 함께 존재
- search를 Tavily MCP server로 붙이는 예시가 있어 실제 MCP consumption을 설명하기 좋다

#### Hermes Agent
- skills-heavy / autonomous product 사례
- coding copilot보다 broader always-on agent에 가깝다
- 이번 주에는 “확장 사례” 정도로 다루면 충분하다

#### OpenClaw
- coding IDE agent라기보다 gateway/product 사례
- MCP 중심 강의의 본론은 아니지만, “agent product ecosystem 확장” 예시로 흥미롭다

---

## 4. 제품 비교용 공통 질문
제품들을 보여줄 때는 아래 질문으로 정리하면 흐름이 깔끔하다.

1. MCP server는 어디서 등록하는가?
2. config file / settings UI / command 중 무엇을 쓰는가?
3. local stdio와 remote HTTP를 둘 다 지원하는가?
4. tool discovery는 자동인가 수동인가?
5. built-in tools와 MCP tools는 어떻게 같이 보이는가?
6. approval / sandbox / permissions와 어떻게 연결되는가?
7. skills / plugins / extensions와 MCP는 어떻게 구분되는가?

---

## 5. 실제 수업에서 추천하는 연결 시연 순서
### 가장 자연스러운 흐름
1. **직접 MCP server 만들기** (chapter 3 / lab 3)
2. **Inspector/Postman으로 확인하기**
3. **PydanticAI 또는 LangChain에 붙여보기**
4. **Codex CLI / Claude Code / OpenCode 같은 product 문서로 config 방식을 비교하기**

이 순서가 좋은 이유는:
- protocol을 먼저 이해하고
- 직접 build해보고
- framework에 attach한 다음
- product UX까지 이어지기 때문

---

## 6. 이번 챕터에서 바로 쓸 수 있는 메시지
수업 중 이런 식으로 정리하면 좋다.

> “MCP server는 그냥 서버 하나를 띄우는 게 아닙니다.  
> 프레임워크 쪽에서는 client/toolset/adapter로 들어가고,  
> product 쪽에서는 config, permissions, tool discovery, approval UX와 결합됩니다.  
> 같은 MCP라도 framework에서 붙는 방식과 product에서 보이는 방식은 층위가 다릅니다.”

---

## 7. 이 챕터가 끝나면 가져가야 하는 것
- MCP는 프레임워크 안에선 client / toolset / adapter로 붙는다
- 제품 안에선 config / permissions / discovery UX와 결합된다
- built-in tool, custom tool, MCP tool, skills, plugins는 같은 것이 아니다
- protocol을 이해한 뒤 product를 보면 훨씬 덜 헷갈린다
- 최종적으로는 직접 만든 MCP server를 framework와 product 양쪽에 붙여볼 수 있다

---

## 8. 참고 레퍼런스
### Framework side
- OpenAI Agents SDK MCP
- PydanticAI MCP Client
- LangChain MCP
- AutoGen Extensions / MCP workbench
- Claude Agent SDK Overview / Permissions / MCP
- Google ADK MCP / MCP toolset
- CrewAI Tools / Agents / Flows

### Product side
- Codex CLI / Codex MCP / Codex Skills / Plugins
- Claude Code Overview / Settings / Permissions / MCP / Subagents
- OpenCode MCP Servers / Skills / Tools
- goose Using Extensions / MCP Servers / Custom Extensions
- Cline MCP Overview / Adding & Configuring
- Gemini CLI MCP Server Guide
- OpenHands MCP / Skills
- Hermes Agent Docs / Architecture / Skills
- OpenClaw docs / blog / trust

## 9. 공식 문서 URL
### Framework-side attachment
- OpenAI Agents SDK MCP: https://openai.github.io/openai-agents-python/mcp/
- PydanticAI MCP Client: https://pydantic.dev/docs/ai/mcp/client/
- LangChain MCP: https://docs.langchain.com/oss/python/langchain/mcp
- AutoGen Overview: https://microsoft.github.io/autogen/stable/
- Claude Agent SDK Overview: https://code.claude.com/docs/en/agent-sdk/overview
- Claude Agent SDK Permissions: https://code.claude.com/docs/en/agent-sdk/permissions
- Google ADK MCP: https://adk.dev/mcp/
- Google ADK MCP tools: https://adk.dev/tools-custom/mcp-tools/
- CrewAI Tools: https://docs.crewai.com/en/concepts/tools

### Product-side attachment
- Codex MCP: https://developers.openai.com/codex/mcp
- Codex CLI: https://developers.openai.com/codex/cli
- Codex Skills: https://developers.openai.com/codex/skills
- Codex Plugins: https://developers.openai.com/codex/plugins
- Claude Code Overview: https://code.claude.com/docs/en/overview
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- Claude Code Settings: https://code.claude.com/docs/en/settings
- Claude Code Permissions: https://code.claude.com/docs/en/permissions
- OpenCode Docs: https://opencode.ai/docs/
- OpenCode MCP Servers: https://opencode.ai/docs/mcp-servers/
- OpenCode Skills: https://opencode.ai/docs/skills/
- goose Using Extensions: https://goose-docs.ai/docs/getting-started/using-extensions/
- goose MCP Servers: https://goose-docs.ai/docs/category/mcp-servers/
- goose Custom Extensions: https://goose-docs.ai/docs/tutorials/custom-extensions/
- Cline MCP Overview: https://docs.cline.bot/mcp/mcp-overview
- Cline Adding & Configuring: https://docs.cline.bot/mcp/adding-and-configuring-servers
- Gemini CLI MCP guide: https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md
- OpenHands Intro: https://docs.openhands.dev/overview/introduction
- OpenHands search via MCP example: https://docs.openhands.dev/openhands/usage/advanced/search-engine-setup
- Hermes Agent Docs: https://hermes-agent.nousresearch.com/docs/
- Hermes Agent Architecture: https://hermes-agent.nousresearch.com/docs/developer-guide/architecture
- OpenClaw Docs: https://docs.openclaw.ai/
- Kakao PlayMCP Toolbox: https://www.kakaocorp.com/page/detail/11865?lang=ENG
