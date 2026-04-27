# Week 5 - Chapter 1
## AI Agent를 만들 때 프레임워크는 툴을 어떻게 제공하는가

## 1. 이 챕터의 역할

이번 챕터는 Week 5 전체에서 가장 바깥쪽 인터페이스를 다룬다.

이번 주의 질문은 단순히 "tool calling이 된다"가 아니다. 더 정확히는 아래 질문에 답해야 한다.

> agent를 만드는 입장에서, framework는 LLM이 사용할 수 있는 tool surface를 어떤 방식으로 선언하게 하고, 어떤 abstraction으로 묶고, 어떤 runtime에 연결하는가?

이 질문을 먼저 분명히 해 두어야 다음 챕터에서 내부 loop를 볼 때 길을 잃지 않는다.

---

## 2. 이 챕터의 핵심 메시지

이 챕터의 핵심 문장은 아래 하나로 압축할 수 있다.

> 프레임워크가 "tool을 제공한다"는 말은 단순히 함수 decorator 하나를 제공한다는 뜻이 아니라,  
> tool declaration, schema generation, registry, runtime binding, approval/deferral, MCP bridge까지 포함한 개발자 경험을 설계한다는 뜻이다.

즉, 우리가 비교해야 하는 것은 "문법"이 아니라 "설계된 층위"다.

---

## 3. 큰 그림

```mermaid
flowchart LR
    User[User Task] --> Host[Agent App / Runtime]
    Host --> Registry[Tool Registry / Toolset]
    Registry --> Local[Local Python Tools]
    Registry --> Hosted[Hosted / Built-in Tools]
    Registry --> MCP[MCP Client]
    MCP --> Server[MCP Server]
    Host --> Model[LLM Provider]
    Model --> Host
```

이 그림에서 이번 챕터가 보는 지점은 세 가지다.

1. 개발자는 tool을 어디에 어떻게 선언하는가
2. framework는 그것을 어떤 registry abstraction으로 모으는가
3. local tool과 MCP-backed tool이 최종적으로 model에게는 어떤 하나의 surface로 보이는가

---

## 4. 먼저 구분해야 하는 세 가지 선택지

이번 주 메인은 code-first framework이지만, 수업 초반에 다음 세 층을 짧게 구분해 두는 것이 좋다.

### 4-1. No-code / visual builder

- 목적: 빠른 자동화 구성, 데모, 업무 workflow 시연
- 장점: 속도, 시각적 이해, 비개발자 친화성
- 한계: 내부 runtime 이해, 미세 제어, custom execution path 분석에는 약함

### 4-2. Low-code / hybrid builder

- 목적: 시각적 구성과 코드 제어를 섞는 방식
- 장점: 데모와 확장이 절충된다
- 한계: 내부 loop와 protocol layer를 깊게 이해하기엔 여전히 추상화가 두껍다

### 4-3. Code-first agent framework

- 목적: 직접 agent runtime을 만들거나 조립
- 장점:
  - tool schema를 어떻게 만드는지 보인다
  - registry와 execution layer가 드러난다
  - memory/history/approval이 어느 층에 붙는지 보인다
  - MCP가 어떤 abstraction으로 승격되는지 보인다
- 이번 주 메인 대상: 여기

---

## 5. "framework가 tool을 제공한다"는 말의 실제 의미

프레임워크를 비교할 때는 아래 체크리스트로 보면 된다.

| 비교 항목 | 질문 |
|---|---|
| Declaration surface | Python 함수/클래스/tool 객체를 어떻게 선언하게 하는가? |
| Schema generation | description, parameter schema, return shape를 어떻게 만든다? |
| Registry abstraction | 단일 tools 리스트인가, toolset/capability/workbench 같은 상위 abstraction이 있는가? |
| Runtime binding | 이 tool이 실제 어느 executor에 연결되는가? |
| Visibility control | step마다 어떤 tool이 model에게 노출되는가? |
| Approval / deferral | 위험한 tool을 막거나 승인 대기 상태로 돌릴 수 있는가? |
| Composition | tool 안에 agent, subagent, handoff를 넣을 수 있는가? |
| MCP bridge | MCP server를 tool source로 취급하는가, adapter로 취급하는가, 별도 lifecycle object로 취급하는가? |

이 표를 먼저 고정하면, 각 프레임워크 문법 차이에 덜 흔들린다.

---

## 6. 이번 주 비교 대상 프레임워크

이번 주 기준으로 1차 비교군은 아래다.

| 프레임워크 | 이 챕터에서 보는 포인트 | 첫 인상 |
|---|---|---|
| OpenAI Agents SDK | function tool, hosted tool, agent-as-tool, MCP를 한 surface에 담는 방식 | 가장 교과서형 |
| PydanticAI | typed tool, toolset, deferred tool, combined toolset | 계약과 제어가 선명함 |
| LangChain / LangGraph | `create_agent`, middleware, `ToolNode`, adapter layer | 데모와 구조 비교 둘 다 좋음 |
| AutoGen | `AssistantAgent`, extensions, `McpWorkbench` | executor/workbench 감각이 뚜렷함 |
| Claude Agent SDK | built-in tools, permissions, sessions, MCP | productized runtime 감각이 강함 |
| Google ADK | `LlmAgent`, toolset, flow, auth resolution | toolset lifecycle를 보기 좋음 |
| CrewAI | Agent/Crew/Flow/tool 패키지 구분 | orchestration 층위를 분리해 본다 |

---

## 7. 프레임워크별 공통 비교 프레임

문서를 읽을 때는 아래 순서로 보는 것이 좋다.

1. 가장 단순한 local tool 선언 예시를 본다
2. schema와 description이 어디서 나오는지 본다
3. 여러 tool을 어떻게 묶는지 본다
4. step마다 tool visibility를 조정할 수 있는지 본다
5. approval/deferral/human-in-the-loop가 있는지 본다
6. MCP server를 어떤 abstraction으로 붙이는지 본다
7. product-like 안전장치가 어느 수준까지 노출되는지 본다

---

## 8. 프레임워크별 상세 메모

## 8-1. OpenAI Agents SDK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/openai-agents-python/docs/tools.md`
- `week5/reference/frameworks/openai-agents-python/src/agents/tool.py`
- `week5/reference/frameworks/openai-agents-python/src/agents/agent.py`

### 이 프레임워크가 tool을 제공하는 방식

- `@function_tool` 로 Python 함수를 function tool로 노출한다.
- local function tool만 있는 것이 아니라 hosted tool, agent-as-tool, MCP-backed tool까지 같은 개념권 안에 넣는다.
- `Agent(..., mcp_servers=[...])` 형태로 MCP를 agent의 tool source 중 하나로 넣는다.
- `ToolSearchTool` 과 `defer_loading=True` 같은 옵션은 "도구 surface 자체를 단계적으로 노출한다"는 감각을 보여준다.

### 수업에서 강조할 포인트

- 이 프레임워크는 "tool"을 함수 wrapper 한 종류로 축소하지 않는다.
- function tools, hosted tools, agent-as-tool, MCP-backed tools를 모두 한 runtime surface에서 다룬다.
- 따라서 "tool abstraction의 폭"을 보여주기에 좋다.

### 이 프레임워크에서 반드시 답해야 할 질문

- schema는 `function_tool`에서 어디서 만들어지는가?
- `agent.as_tool(...)` 류의 abstraction은 왜 필요한가?
- MCP server에서 발견한 tool은 local function tool과 어떤 공통 타입으로 다뤄지는가?
- `defer_loading=True`는 model이 tool inventory를 바라보는 방식에 어떤 영향을 주는가?

### 수업용 한 줄 요약

OpenAI Agents SDK는 "tool surface를 얼마나 다양한 source에서 모아 하나의 agent interface로 합칠 수 있는가"를 보기 가장 좋은 교과서형 프레임워크다.

---

## 8-2. PydanticAI

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/pydantic-ai/docs/tools.md`
- `week5/reference/frameworks/pydantic-ai/docs/toolsets.md`
- `week5/reference/frameworks/pydantic-ai/docs/deferred-tools.md`
- `week5/reference/frameworks/pydantic-ai/docs/mcp/client.md`
- `week5/reference/frameworks/pydantic-ai/pydantic_ai_slim/pydantic_ai/builtin_tools/__init__.py`

### 이 프레임워크가 tool을 제공하는 방식

- `@agent.tool_plain` 같은 decorator로 tool을 선언한다.
- 여러 tool은 `toolsets=[...]` 로 묶는다.
- 문서상 핵심 표현은 "all tools and toolsets are gathered into a single combined toolset" 이다.
- 즉 PydanticAI는 개별 tool보다 "조합된 toolset" abstraction을 매우 전면에 둔다.
- deferred tools를 통해 승인 필요 작업이나 외부 실행 작업을 agent run 안에서 미루거나 분리할 수 있다.

### 왜 중요한가

- tool declaration과 execution control을 분리해서 보기 쉽다.
- 단순히 함수 몇 개를 등록하는 수준이 아니라, step별 visibility, wrapper, capability, history processing까지 도구 ecosystem을 조립하는 느낌이 강하다.
- MCP server도 결국 toolset으로 agent에 들어오기 때문에 chapter 4와 연결하기 좋다.

### 이 프레임워크에서 반드시 답해야 할 질문

- combined toolset은 언제 조립되는가?
- `prepare_tools` 는 execution을 바꾸는가, visibility를 바꾸는가?
- deferred tool call은 stop-the-world 방식과 inline resolving 방식 중 무엇을 지원하는가?
- MCP server는 plain tool list가 아니라 왜 toolset abstraction으로 다뤄지는가?

### 수업용 한 줄 요약

PydanticAI는 "tool contract와 runtime control을 typed, composable way로 설계하면 어떤 모양이 되는가"를 보여준다.

---

## 8-3. LangChain / LangGraph

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py`
- `week5/reference/frameworks/langgraph/libs/prebuilt/README.md`
- `week5/reference/frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py`
- `week5/reference/frameworks/langgraph/README.md`

### 이 프레임워크가 tool을 제공하는 방식

- LangChain 쪽 진입점은 `create_agent(...)` 다.
- LangGraph 쪽 핵심 실행 abstraction은 `ToolNode` 다.
- 즉 "개발자가 쓰는 high-level surface" 와 "실제로 tool call을 실행하는 node" 가 분리되어 있다.
- middleware, state, persistence와 함께 tool execution을 어디에 두는지가 잘 드러난다.

### 왜 중요한가

- 첫 데모용으로 좋다. `create_agent(model, tools=[...])` 는 설명이 쉽다.
- 동시에 내부로 내려가면 LangGraph `ToolNode` 로 tool execution을 노드화한 설계를 볼 수 있다.
- 나중에 "agent loop는 결국 graph/stateful runtime으로 환원될 수 있다"는 설명으로 연결하기 쉽다.

### 이 프레임워크에서 반드시 답해야 할 질문

- `create_agent` 는 도대체 어디까지 해 주는가?
- tool registry는 단순 리스트인가, graph node 초기화 시점에 고정되는가?
- validation / error handling / parallel execution은 `ToolNode` 어느 층에서 처리되는가?
- MCP는 native core 개념이 아니라 adapter layer로 들어오는가?

### 수업용 한 줄 요약

LangChain/LangGraph는 "tool-using agent를 쓰기 쉽게 만드는 surface" 와 "실제 tool execution node" 를 분리해서 보여주는 대표 사례다.

---

## 8-4. AutoGen

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/autogen/README.md`
- `week5/reference/frameworks/autogen/python/docs/src/index.md`
- `week5/reference/frameworks/autogen/python/README.md`

### 이 프레임워크가 tool을 제공하는 방식

- `AssistantAgent(..., tools=[...])` 로 local tool을 붙인다.
- MCP 쪽은 `autogen_ext.tools.mcp.McpWorkbench` 와 `StdioServerParams` 같은 별도 abstraction으로 붙인다.
- 여기서는 MCP가 단순 tool list가 아니라 workbench/lifecycle object로 다뤄진다는 감각이 중요하다.

### 왜 중요한가

- AutoGen은 AgentChat/Core/Extensions 층이 나뉘어 있어 어디가 고수준 UX이고 어디가 확장 지점인지 구분하기 쉽다.
- tool use, code execution, MCP가 모두 extensions/workbench 영역과 가까이 놓인다.

### 이 프레임워크에서 반드시 답해야 할 질문

- local tools와 MCP-backed tools의 등록 감각이 왜 다른가?
- `AssistantAgent` 와 `McpWorkbench` 사이의 책임 경계는 어디인가?
- workbench가 session initialization / cleanup을 관리한다는 것은 어떤 의미인가?

### 수업용 한 줄 요약

AutoGen은 MCP를 "tool source" 이면서 동시에 "managed session" 으로 보는 관점을 보여준다.

---

## 8-5. Claude Agent SDK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/claude-agent-sdk-python/README.md`
- `week5/reference/frameworks/claude-agent-sdk-python/src/claude_agent_sdk/_internal/query.py`
- `week5/reference/frameworks/claude-agent-sdk-python/src/claude_agent_sdk/_internal/transport/subprocess_cli.py`
- `week5/reference/frameworks/claude-agent-sdk-python/tests/test_types.py`

### 이 프레임워크가 tool을 제공하는 방식

- README 기준으로 `@tool` decorator, `mcp_servers={...}`, `allowed_tools`, `permission_mode`, session controls가 한 묶음으로 등장한다.
- 이 말은 tool use가 product-like permission model과 강하게 결합되어 있다는 뜻이다.
- tool surface 자체보다 "어떤 tool이 허용되는가" 가 매우 중요한 구성 요소로 노출된다.

### 왜 중요한가

- 이 SDK는 순수 연구용 framework보다 실제 product runtime의 감각이 훨씬 강하다.
- 같은 tool abstraction이라도 permission model, session continuity, CLI subprocess transport까지 같이 생각해야 함을 보여준다.

### 이 프레임워크에서 반드시 답해야 할 질문

- MCP tool 허용 범위는 `allowed_tools` 와 어떤 관계인가?
- `permission_mode` 는 runtime loop의 어느 지점에 개입하는가?
- built-in tool과 MCP tool을 동일한 allowlist 정책으로 관리할 수 있는가?

### 수업용 한 줄 요약

Claude Agent SDK는 "tool 제공"을 permission-aware runtime 구성까지 포함한 일로 본다.

---

## 8-6. Google ADK

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/adk-python/README.md`
- `week5/reference/frameworks/adk-python/src/google/adk/runners.py`
- `week5/reference/frameworks/adk-python/src/google/adk/flows/llm_flows/base_llm_flow.py`
- `week5/reference/frameworks/adk-python/contributing/samples/mcp_stdio_agent/README.md`

### 이 프레임워크가 tool을 제공하는 방식

- `LlmAgent(..., tools=[...])` 로 tool을 붙인다.
- runner와 flow가 agent tree의 toolset을 수집하고 정리한다.
- `base_llm_flow.py` 에서는 toolset auth resolution, tool listing, flow 단계에서의 실행 제어 감각이 드러난다.

### 왜 중요한가

- ADK는 "tool을 붙였다" 이후를 runtime/flow 관점에서 꽤 많이 드러낸다.
- 특히 toolset cleanup, auth resolution, long-running flow 안의 tool lifecycle이 보인다.

### 이 프레임워크에서 반드시 답해야 할 질문

- ADK는 왜 tool이 아니라 toolset 단위 cleanup에 신경을 쓰는가?
- auth가 필요한 toolset은 모델 호출 전에 어떻게 준비되는가?
- root agent / sub agent 구조에서 toolset은 어떻게 수집되는가?

### 수업용 한 줄 요약

Google ADK는 tool을 "agent가 갖는 리스트" 로만 보지 않고, flow 안에서 준비되고 닫혀야 하는 runtime resource로도 본다.

---

## 8-7. CrewAI

### 먼저 볼 로컬 경로

- `week5/reference/frameworks/crewai/README.md`
- `week5/reference/frameworks/crewai/lib/crewai-tools/src/`

### 이 프레임워크가 tool을 제공하는 방식

- `Agent(..., tools=[...])` 자체는 단순하다.
- 하지만 CrewAI는 agent 협업인 Crew, event-driven orchestration인 Flow, 별도 tool 패키지, skill/docs MCP 활용까지 ecosystem을 넓게 가져간다.
- 따라서 "tool declaration syntax" 자체보다 "tool이 orchestration 구조에서 어떤 역할을 하는가"를 보는 편이 중요하다.

### 왜 중요한가

- 다른 프레임워크들이 tool runtime loop에 집중한다면, CrewAI는 조합과 orchestration 층을 강조한다.
- 발표에서 "tool system이 강하다고 해서 다 같은 설계는 아니다"는 반례로 좋다.

### 이 프레임워크에서 반드시 답해야 할 질문

- tool은 individual agent의 능력인가, crew orchestration의 재료인가?
- Flow와 Crew가 함께 있을 때 tool 호출의 책임은 어디에 놓이는가?
- MCP는 runtime core인지 ecosystem extension인지?

### 수업용 한 줄 요약

CrewAI는 tool declaration보다 orchestration 구조 속에서 tool을 어디에 배치하는지가 더 중요하다.

---

## 9. 챕터 1에서 학생들이 반드시 남겨야 하는 관찰

이 챕터를 보고 나면 최소한 아래 네 가지는 남아야 한다.

1. decorator 하나가 중요한 것이 아니라, 그 뒤의 registry/runtime/permission 설계가 더 중요하다.
2. 어떤 프레임워크는 tool을 list로, 어떤 프레임워크는 toolset/workbench/capability로 다룬다.
3. MCP는 대개 "또 하나의 tool source" 로 편입되지만, 편입 방식은 프레임워크마다 다르다.
4. 실제 product로 갈수록 tool abstraction은 permissions, sessions, sandbox와 강하게 결합된다.

---

## 10. 데모 선택 추천

이번 주 첫 데모는 너무 복잡하게 시작하지 않는 것이 좋다.

### 추천

- 챕터 1 데모용 첫 사례: LangChain 또는 OpenAI Agents SDK
- 이유:
  - local tool 선언이 단순하다
  - "tool을 model에게 보여주고 결과를 다시 넣는다"는 외형이 분명하다
  - 이후 chapter 2의 runtime loop 설명으로 자연스럽게 넘어갈 수 있다

### 보조 비교용

- PydanticAI: typed toolset, deferred tool
- AutoGen: workbench 관점
- Claude Agent SDK: permission-aware tool runtime

---

## 11. 발표자가 들고 가면 좋은 질문

1. 이 프레임워크는 local tool을 어떤 객체로 감싼 뒤 model에게 보여주는가?
2. tool description과 parameter schema는 어디서 만들어지는가?
3. 여러 tool을 단순 list 이상으로 묶는 abstraction이 있는가?
4. step마다 tool visibility를 바꿀 수 있는가?
5. approval 또는 defer가 first-class 개념인가?
6. MCP server는 tool list인가, toolset인가, session-managed object인가?
7. built-in tool과 external tool을 같은 registry에서 다루는가?

---

## 12. 다음 챕터로 넘어가는 연결 문장

1챕터에서 본 것은 어디까지나 겉면이다.

다음 챕터에서는 아래 문장을 증명해야 한다.

> 프레임워크가 tool을 "제공"하는 것처럼 보이더라도, 실제 내부에서는  
> schema를 만들고, registry에 넣고, model output을 파싱하고, dispatcher가 실행하고, 결과를 history에 다시 주입하는 공통 runtime loop가 존재한다.

즉 chapter 2는 "문법 비교" 에서 "runtime anatomy" 로 내려가는 파트다.
