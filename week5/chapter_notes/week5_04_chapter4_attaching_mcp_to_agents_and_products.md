# Week 5 - Chapter 4
## 그러면 이 MCP를 실제 agent / product에는 어떻게 붙이는가

## 1. 이 챕터의 역할

3챕터가 MCP protocol 그 자체를 설명했다면, 4챕터는 integration layer를 설명한다.

이번 챕터의 질문은 아래 하나다.

> MCP server가 있다고 해서 끝이 아니다.  
> framework/product 안에서 그 server는 어느 레이어에 붙고, 발견된 capability는 어떤 registry로 들어가며, model은 최종적으로 무엇을 보게 되는가?

---

## 2. 가장 먼저 보여줄 공통 구조

```mermaid
flowchart LR
    User --> Host[Agent Framework or Product]
    Host --> MCPClient[MCP Client Layer]
    MCPClient --> MCPServer[MCP Server]
    MCPServer --> External[External Tools / Docs / DB / API]

    Host --> Registry[Tool Registry / Toolset]
    Registry --> Model[LLM]
    Model --> Host
```

### 여기서 바로 잡아야 할 포인트

1. MCP client는 보통 host/runtime 내부에 있다
2. MCP server가 advertising한 capability는 host registry/toolset으로 흡수된다
3. 모델은 raw server를 모른다
4. product에서는 여기에 config, permissions, sandbox, approval UX가 추가된다

---

## 3. 프레임워크 안에서 MCP가 붙는 방식

프레임워크 관점에서는 아래 질문으로 보면 된다.

| 질문 | 의미 |
|---|---|
| Attach surface는 무엇인가? | `mcp_servers`, toolset, adapter, workbench 등 |
| Lifecycle owner는 누구인가? | agent, context manager, runner, product process |
| Discovery 결과는 어디로 가는가? | tools list, toolset, registry, graph node |
| Approval은 어디에 있나? | tool level, runtime level, product level |
| Model이 최종적으로 보는 것은 무엇인가? | normalized tool specs only, plus maybe resources/prompts indirection |

---

## 4. 프레임워크별 MCP attachment 메모

## 4-1. OpenAI Agents SDK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/openai-agents-python/src/agents/agent.py`
- `week5/reference/frameworks/openai-agents-python/docs/tools.md`

### 관찰 포인트

- `Agent(..., mcp_servers=[...])` 라는 attach surface가 직접 존재한다.
- 즉 MCP는 별도 subsystem이 아니라 agent tool surface의 한 source로 편입된다.
- `agent.py` 에서 MCP util을 통해 function tool 형태로 끌어오는 흔적을 볼 수 있다.

### 발표용 해석

OpenAI Agents SDK는 MCP를 "외부 protocol" 로 존중하면서도, developer experience 상으로는 agent가 쓸 수 있는 tool inventory의 한 축으로 평평하게 만든다.

### 학생이 남겨야 할 질문

- local function tool과 MCP-derived tool은 최종적으로 같은 registry에 들어가는가?
- discovery된 tool은 어느 시점에 model-facing schema로 변환되는가?

---

## 4-2. PydanticAI

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/pydantic-ai/docs/mcp/client.md`
- `week5/reference/frameworks/pydantic-ai/docs/toolsets.md`
- `week5/reference/frameworks/pydantic-ai/docs/deferred-tools.md`

### 관찰 포인트

- `MCPServerStdio`, `MCPServerSSE`, `MCPServerStreamableHTTP` 류의 client abstraction이 있다.
- MCP server는 agent 안에서 toolset으로 취급된다.
- `async with ...` 형태로 connection/process lifecycle을 관리한다.

### 발표용 해석

PydanticAI는 MCP를 가장 "정직하게" toolset abstraction으로 승격시키는 Python framework 중 하나다.

### 학생이 남겨야 할 질문

- discovered tools가 combined toolset에 언제 합쳐지는가?
- MCP 연결 lifecycle과 agent run lifecycle은 어떻게 겹치는가?

---

## 4-3. LangChain / LangGraph

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py`
- `week5/reference/frameworks/langgraph/libs/sdk-py/langgraph_sdk/runtime.py`
- `week5/reference/frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py`

### 관찰 포인트

- LangChain 계열은 MCP를 native core type보다는 adapter layer로 붙이는 감각이 강하다.
- MCP에서 발견한 tool들을 LangChain tool abstraction으로 끌어온 뒤 `create_agent(..., tools=...)` 에 넣는 식이다.
- LangGraph 쪽으로 내려가면 이 tool들이 `ToolNode` 실행 흐름으로 들어간다.

### 발표용 해석

LangChain/LangGraph는 "protocol은 MCP가 담당하고, agent abstraction은 LangChain이 담당한다"는 층위 분리를 보여준다.

### 학생이 남겨야 할 질문

- MCP adapter는 언제 tools list를 materialize하는가?
- LangGraph stateful runtime 안에서 MCP-derived tool도 local tool과 동일하게 실행되는가?

---

## 4-4. AutoGen

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/autogen/README.md`
- `week5/reference/frameworks/autogen/python/README.md`

### 관찰 포인트

- `McpWorkbench(server_params)` 를 명시적으로 만든 뒤 `AssistantAgent(..., workbench=mcp)` 에 넘긴다.
- stdio/SSE 등의 transport params가 workbench를 통해 관리된다.

### 발표용 해석

AutoGen은 MCP attachment를 "agent에 tool list 하나 더 넣는다"기보다 "managed workbench를 agent 옆에 붙인다"는 감각으로 설명하는 편이 맞다.

---

## 4-5. Claude Agent SDK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/claude-agent-sdk-python/README.md`
- `week5/reference/frameworks/claude-agent-sdk-python/tests/test_types.py`
- `week5/reference/frameworks/claude-agent-sdk-python/e2e-tests/test_tool_permissions.py`

### 관찰 포인트

- `mcp_servers` 와 `allowed_tools`, `permission_mode`, session controls가 함께 보인다.
- 즉 MCP attachment는 permission model 밖의 별도 옵션이 아니다.

### 발표용 해석

Claude Agent SDK는 MCP를 productized runtime의 일부로 보고, permission/session 정책과 함께 다룬다.

---

## 4-6. Google ADK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/adk-python/contributing/samples/mcp_stdio_agent/README.md`
- `week5/reference/frameworks/adk-python/src/google/adk/runners.py`
- `week5/reference/frameworks/adk-python/src/google/adk/flows/llm_flows/base_llm_flow.py`

### 관찰 포인트

- toolset auth resolution과 cleanup이 runtime에 명시되어 있다.
- agent tree 전체에서 toolsets를 수집하고 닫는 로직이 보인다.

### 발표용 해석

ADK는 MCP attachment를 flow/runtime lifecycle의 일부로 이해하는 편이 정확하다.

---

## 4-7. CrewAI

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/crewai/README.md`
- `week5/reference/frameworks/crewai/lib/crewai-tools/src/`

### 관찰 포인트

- 이 프레임워크는 순수 MCP client attachment보다 orchestration, tool ecosystem, skills/docs integration 감각이 더 강하다.

### 발표용 해석

CrewAI는 chapter 4의 메인 데모 후보라기보다, "tool ecosystem을 orchestration product로 확장했을 때 무엇이 중요해지는가"를 보여주는 비교군이다.

---

## 5. 프레임워크 쪽에서 공통으로 남겨야 하는 결론

1. MCP는 거의 항상 "tool source" 로 편입된다.
2. 하지만 편입 방식은 `mcp_servers`, `toolset`, `adapter`, `workbench` 로 다르다.
3. 가장 큰 차이는 discovery 결과가 어디에 들어가느냐보다 lifecycle을 누가 소유하느냐다.
4. framework가 product화될수록 permissions/session/sandbox와 더 강하게 묶인다.

---

## 6. 이제 product / coding agent 쪽으로 넘어가기

완성형 product를 볼 때는 아래 질문이 더 중요해진다.

| 질문 | 의미 |
|---|---|
| 설정 파일에서 MCP server를 어디에 적는가? | config surface |
| built-in tool과 MCP tool은 어떻게 합쳐지는가? | registry merge |
| 승인 정책은 어디서 관리되는가? | approval / trust |
| repo instructions / skills / policy는 어디서 섞이는가? | context assembly |
| runtime shutdown/reload는 누가 책임지는가? | lifecycle |

즉 product 분석은 framework보다 더 운영적이고 UX적인 질문을 다룬다.

---

## 7. Product별 MCP attachment 메모

## 7-1. Codex

### 먼저 볼 로컬 경로

- `week5/reference/agents/codex/docs/config.md`
- `week5/reference/agents/codex/docs/sandbox.md`
- `week5/reference/agents/codex/docs/agents_md.md`
- `week5/reference/agents/codex/AGENTS.md`
- `week5/reference/agents/codex/codex-rs/core-skills/src/loader.rs`

### 관찰 포인트

- `config.toml` 의 `mcp_servers` 로 server를 등록한다.
- 서버 단위 기본 approval mode와 per-tool override가 있다.
- skill loading, AGENTS.md, sandbox, approvals가 하나의 product system으로 묶인다.
- repo의 AGENTS.md는 MCP tool call mutation에 `mcp_connection_manager.rs` 를 우선 보라고 직접 안내한다.

### 발표용 해석

Codex는 MCP attachment를 단순 plugin 등록이 아니라 config + approvals + sandbox + instructions system 속에 넣는다.

### 발표에서 던질 질문

- built-in tools와 MCP tools는 approval policy 상에서 어떻게 같은 테이블에 올라가는가?
- repo-local instructions와 MCP-derived capability는 어느 순서로 context에 섞이는가?

---

## 7-2. OpenCode

### 먼저 볼 로컬 경로

- `week5/reference/agents/opencode/README.md`
- `week5/reference/agents/opencode/internal/config/config.go`
- `week5/reference/agents/opencode/cmd/root.go`
- `week5/reference/agents/opencode/opencode-schema.json`
- `week5/reference/agents/opencode/internal/message/message.go`

### 관찰 포인트

- `mcpServers` 가 config schema에 직접 존재한다.
- startup에서 `initMCPTools(...)` 로 MCP tools를 조기 초기화한다.
- README는 MCP tools가 built-in tools alongside automatically available 하다고 설명한다.
- permission model도 built-in과 같은 UX 레이어를 공유한다.

### 발표용 해석

OpenCode는 "config-driven MCP registration -> tool discovery -> built-in과 병합된 runtime surface" 라는 흐름이 가장 명시적으로 보이는 사례다.

### 발표에서 던질 질문

- startup 시점 eager discovery가 좋은가, lazy discovery가 좋은가?
- message model에서 tool_call / tool_result는 어떤 파트 타입으로 저장되는가?

---

## 7-3. Goose

### 먼저 볼 로컬 경로

- `week5/reference/agents/goose/README.md`
- `week5/reference/agents/goose/SECURITY.md`
- `week5/reference/agents/goose/AGENTS.md`
- `week5/reference/agents/goose/crates/goose/src/session/extension_data.rs`

### 관찰 포인트

- Goose는 MCP를 extension 언어로 포장한다.
- README는 70+ extensions via MCP 를 전면에 내세운다.
- SECURITY.md는 trusted MCP extensions만 연결하라고 강하게 경고한다.
- session 쪽에서는 extension state를 따로 저장하는 구조가 보인다.

### 발표용 해석

Goose는 MCP를 단순 protocol보다 "확장 생태계" 로 제품화한 사례다.

### 발표에서 던질 질문

- extension이라는 제품 언어는 MCP를 사용자에게 더 쉽게 설명하는가?
- extension state가 session에 붙는다는 것은 무엇을 의미하는가?

---

## 7-4. Cline

### 먼저 볼 로컬 경로

- `week5/reference/agents/cline/README.md`
- `week5/reference/agents/cline/src/services/mcp/StreamableHttpReconnectHandler.ts`
- `week5/reference/agents/cline/src/services/mcp/McpOAuthManager.ts`
- `week5/reference/agents/cline/src/services/uri/SharedUriHandler.ts`

### 관찰 포인트

- README는 MCP를 custom tool creation/install flow와 함께 설명한다.
- editor-native product답게 reconnect, OAuth callback, URI handling, GUI approval이 중요하다.
- 즉 Cline은 "tool discovery" 못지않게 "연결을 유지하고 인증을 완료하는 UX" 가 중요하다.

### 발표용 해석

Cline은 MCP를 IDE 안의 user-facing tool extension workflow로 제품화한다.

### 발표에서 던질 질문

- editor product에서 MCP attachment의 핵심은 protocol 그 자체인가, 설치/인증/재연결 UX인가?

---

## 7-5. Gemini CLI

### 먼저 볼 로컬 경로

- `week5/reference/agents/gemini-cli/docs/tools/mcp-server.md`
- `week5/reference/agents/gemini-cli/docs/tools/mcp-resources.md`
- `week5/reference/agents/gemini-cli/docs/reference/configuration.md`
- `week5/reference/agents/gemini-cli/integration-tests/test-mcp-support.test.ts`
- `week5/reference/agents/gemini-cli/packages/sdk/src/session.test.ts`

### 관찰 포인트

- 문서가 discovery layer와 execution layer를 꽤 선명하게 분리해 설명한다.
- `settings.json` 의 `mcpServers` 와 global `mcp` 설정을 함께 사용한다.
- resources까지 first-class로 설명한다.
- 테스트 경로가 많아서 attachment 이후 실제 behavior를 검증하기 좋다.

### 발표용 해석

Gemini CLI는 MCP attachment를 product config, discovery pipeline, execution wrapper, resource reference UX까지 넓게 드러내는 좋은 문서형 사례다.

### 발표에서 던질 질문

- include/exclude tool allowlist는 runtime safety와 DX 사이에서 어떤 tradeoff를 만드는가?
- resources를 `@server://resource/path` 같은 reference로 쓰는 UX는 tool invocation과 어떻게 다른가?

---

## 7-6. OpenHands

### 먼저 볼 로컬 경로

- `week5/reference/agents/openhands/AGENTS.md`
- `week5/reference/agents/openhands/skills/README.md`
- `week5/reference/agents/openhands/openhands/server/routes/mcp.py`
- `week5/reference/agents/openhands/openhands/server/app.py`

### 관찰 포인트

- OpenHands는 소비자(client) 역할뿐 아니라 자체 MCP server 제공자 역할도 함께 보인다.
- `server/routes/mcp.py` 에서 FastMCP 기반 tool들을 정의하고, `server/app.py` 에서 `/mcp` 로 mount 한다.
- skills/microagents와 app server 구조가 함께 존재한다.

### 발표용 해석

OpenHands는 "product가 MCP server를 소비하는 쪽" 만이 아니라 "product 자신이 MCP server를 제공하는 쪽" 도 볼 수 있는 흥미로운 사례다.

### 발표에서 던질 질문

- coding agent product가 왜 자체 MCP server를 노출하려 할까?
- skills와 MCP server capability는 어떤 관계인가?

---

## 7-7. Hermes Agent

### 먼저 볼 로컬 경로

- `week5/reference/agents/hermes-agent/RELEASE_v0.8.0.md`
- `week5/reference/agents/hermes-agent/cron/scheduler.py`
- `week5/reference/agents/hermes-agent/batch_runner.py`

### 관찰 포인트

- release notes 기준으로 MCP OAuth, toolset naming, skills config, request-scoped hooks가 활발히 다뤄진다.
- runtime 전체가 toolsets/skills 중심으로 설계된 흔적이 강하다.

### 발표용 해석

Hermes Agent는 MCP attachment를 skill-heavy, persistent agent product 문맥에서 이해하기 좋은 사례다.

---

## 7-8. OpenClaw

### 먼저 볼 로컬 경로

- `week5/reference/agents/openclaw/src/mcp/channel-bridge.ts`
- `week5/reference/agents/openclaw/src/mcp/channel-server.ts`
- `week5/reference/agents/openclaw/src/mcp/channel-tools.ts`
- `week5/reference/agents/openclaw/src/mcp/plugin-tools-serve.ts`
- `week5/reference/agents/openclaw/src/infra/exec-approvals.ts`
- `week5/reference/agents/openclaw/CHANGELOG.md`

### 관찰 포인트

- MCP 관련 파일이 별도 subsystem처럼 존재한다.
- changelog에서도 bundled MCP runtime lifecycle, config reload, approvals, parity 문제가 반복해서 등장한다.
- 즉 OpenClaw는 MCP를 사소한 plugin이 아니라 product core subsystem으로 취급한다.

### 발표용 해석

OpenClaw는 대규모 product에서 MCP attachment가 runtime lifecycle, approval, plugin system, config reload 문제와 얼마나 강하게 엮이는지를 보여준다.

### 발표에서 던질 질문

- product 규모가 커질수록 MCP는 왜 별도 subsystem이 되는가?
- config reload와 session cleanup은 왜 중요한가?

---

## 7-9. Claude Code

### 메모

- 이번 로컬 clone 세트에는 포함하지 않았지만, product 문서 비교군으로는 매우 중요하다.
- chapter 4에서는 docs 중심 비교군으로만 짧게 언급하는 편이 적절하다.
- 비교 포인트는 permissions, settings scope, MCP registration, subagent/tool policy다.

---

## 8. Framework와 Product의 차이를 한 표로 정리

| 관점 | Framework | Product |
|---|---|---|
| 주요 사용자 | agent 개발자 | 최종 사용자 / 팀 |
| 핵심 질문 | 어떻게 붙이고 조립하지? | 어떻게 설정하고 안전하게 운영하지? |
| MCP attach surface | code API, toolset, adapter | config file, settings UI, extension install |
| 주요 concern | schema, lifecycle, registry | approval, auth, sandbox, UX, reload |
| 결과물 | tool-using runtime | usable coding agent experience |

---

## 9. 발표 흐름 추천

이번 챕터는 아래 순서로 전개하는 것이 가장 자연스럽다.

1. framework 안에서 MCP가 붙는 공통 그림을 보여준다
2. OpenAI Agents SDK / PydanticAI / LangChain 세 개를 메인 비교군으로 짚는다
3. AutoGen / Claude Agent SDK / ADK는 보조 비교군으로 짧게 본다
4. product로 넘어가 Codex / OpenCode / Gemini CLI를 메인 사례로 잡는다
5. Goose / Cline / OpenHands / OpenClaw는 product 전략 차이를 보여주는 보조 사례로 붙인다

이렇게 하면 chapter 4가 너무 산만해지지 않는다.

---

## 10. 데모 우선순위 추천

### 가장 교육적인 1차 데모

1. Python stdio MCP server 하나를 만든다
2. LangChain 또는 PydanticAI agent에 붙인다
3. 같은 server를 Codex/OpenCode/Gemini CLI 중 하나에 다시 붙인다

### 이 순서가 좋은 이유

- framework attachment와 product attachment를 한 번에 비교할 수 있다
- "같은 server가 다른 host에서 어떻게 보이는가"가 즉시 드러난다
- MCP의 가치가 재사용성이라는 점이 자연스럽게 보인다

---

## 11. 학생들이 꼭 남겨야 하는 결론

1. MCP는 protocol이지만, 실제 가치는 host integration에서 드러난다.
2. framework 쪽에서는 registry/toolset/lifecycle 문제가 핵심이다.
3. product 쪽에서는 config/approval/auth/sandbox/UX 문제가 핵심이다.
4. 같은 MCP server라도 host가 다르면 tool surface, approval UX, resource 사용 방식이 달라진다.

---

## 12. Week 5 전체를 닫는 문장

Week 5 전체를 한 문장으로 닫으면 아래와 같다.

> tool-using AI agent를 이해하려면  
> "모델이 도구를 쓴다"는 표면 설명을 넘어서  
> framework가 tool surface를 어떻게 제공하는지, runtime loop가 어떻게 실행되는지,  
> MCP가 어떤 protocol layer인지, 그리고 그것이 실제 framework/product에 어떻게 붙는지까지  
> 하나의 큰 그림으로 봐야 한다.

이 문장까지 오면, 마지막 과제인 "직접 MCP server를 만들고 coding agent에 붙여 데모하기" 가 자연스럽게 정당화된다.
