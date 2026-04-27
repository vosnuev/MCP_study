# Week 5 - Chapter 1
## AI Agent를 만들 때 프레임워크는 툴을 어떻게 제공하는가

이 챕터의 목적은 **“tool-using AI agent를 만드는 사람의 입장”** 에서 바깥쪽 인터페이스를 먼저 보는 것이다.

즉, 아직 내부 runtime loop를 깊게 파기 전에 먼저 아래를 보여주는 챕터다.

- 어떤 선택지가 있는가
- 코드로 만드는 경우 프레임워크는 툴을 어떻게 선언하게 하는가
- 어떤 문서들을 먼저 읽어야 하는가
- 우리가 실제 데모에서는 어떤 조합으로 갈 것인가

---

## 0. 이 챕터의 메시지
이번 주는 prompting 강의가 아니다.  
이번 챕터의 목적도 prompt 문구를 예쁘게 다듬는 데 있지 않다.

핵심은:

> **agent를 만드는 입장에서, framework가 LLM에 tool surface를 어떤 식으로 제공하게 설계되어 있는가**

를 보는 것이다.

---

## 1. 먼저 보여줄 큰 그림
가장 바깥쪽에서 보면 흐름은 대략 이렇게 보인다.

```mermaid
flowchart LR
    User[User / Task] --> App[Agent App or Runtime]
    App --> Model[LLM Provider]
    App --> Registry[Tool Definition / Registry]
    Registry --> Local[Local Tools]
    Registry --> MCP[MCP Client]
    MCP --> Server[MCP Server]
    Server --> Ext[External API / Files / DB / SaaS]
```

이 챕터에서는 여기서 특히 아래를 본다.

- App/runtime이 tool definition을 어떻게 모으는가
- tool이 model에게 어떤 형식으로 노출되는가
- local tool과 MCP-backed tool이 프레임워크 안에서 어떤 식으로 함께 보이는가

---

## 2. 먼저 짚고 갈 방법론적 선택지
수업 첫 부분에서 한 번 언급할 만한 메시지다.

### 2-1. 완전 코드 방식만 있는 것은 아니다
실제로는 세 가지 정도의 선택지가 있다.

1. **No-code / visual workflow builder**
2. **Low-code / hybrid builder**
3. **Code-first framework**

### 2-2. 이번 주 수업은 어디에 집중하나
이번 주 수업의 메인은 3번이다.

- OpenAI Agent Builder
- GPT Builder / Workspace Agents
- n8n AI Workflow Builder
- AutoGen Studio

같은 툴도 분명 가치가 있지만, 이번 주차는
**tool calling 내부 구조와 MCP attachment를 이해해야 하므로 코드-first 쪽을 메인**으로 잡는다.

### 2-3. 그래도 no-code/low-code를 한 번 언급하는 이유
초반에 짧게 이렇게 말하면 충분하다.

- 단순 반복 업무나 사내 업무 자동화는 n8n 같은 툴이 더 빠를 수 있다.
- visual builder는 워크플로우 자체를 빠르게 시연하기 좋다.
- 하지만 내부 구조를 이해하고 세밀한 커스터마이징을 하려면 결국 코드-first framework를 봐야 한다.

---

## 3. 이번 챕터에서 메인으로 볼 프레임워크
이번 챕터는 아래 프레임워크들을 **문서 기준**으로 비교하면 된다.

| 프레임워크 | 이번 챕터에서 보는 포인트 | 비고 |
|---|---|---|
| OpenAI Agents SDK | tool categories, function tools, hosted tools, MCP, agent-as-tool | 대표 교과서형 |
| PydanticAI | typed tool, toolsets, deferred tool, history + MCP | typed contract가 강점 |
| LangChain / LangGraph | create_agent, tools, middleware, MCP adapters | 첫 데모용으로 적합 |
| AutoGen | tools, extensions, code execution, MCP workbench | 구조 비교에 좋음 |
| Claude Agent SDK | built-in tools, MCP, permissions, sessions | Claude Code와 연결됨 |
| Google ADK | tool calls, runtime, MCP toolset, integrations | Google 계열 비교군 |
| CrewAI | tools / agents / flows / MCP / apps / skills 구분 | 계층 구분이 선명함 |

---

## 4. 프레임워크별로 공식 문서에서 먼저 볼 페이지
이 파트는 나중에 코드베이스를 열기 전 **문서 리서치 체크리스트** 역할을 한다.

---

### 4-1. OpenAI Agents SDK
#### 먼저 볼 문서
- Agents
- Tools
- MCP
- (필요하면) Responses API의 MCP & Connectors

#### 여기서 뽑아야 할 것
- tool 카테고리를 몇 개로 나누는가
- Python function을 tool로 감싸는 방식은 무엇인가
- hosted tool과 local/runtime tool이 어떻게 구분되는가
- agent를 또 다른 tool로 사용하는 abstraction이 있는가
- MCP server를 agent에 붙일 때 어떤 필드를 쓰는가

#### 수업에서 강조할 포인트
- function tools만 있는 게 아니라 hosted tools, agents-as-tools, MCP-backed tools까지 함께 다룸
- “tool surface를 얼마나 다양한 층위로 추상화하는가”를 보기 좋다

---

### 4-2. PydanticAI
#### 먼저 볼 문서
- Tools
- Advanced Tool Features
- Message History
- MCP Client / MCP Server

#### 여기서 뽑아야 할 것
- typed tool 선언 방식
- toolset abstraction
- message history가 tool call/return pair를 어떻게 다루는가
- deferred tools / defer loading이 어떤 문제를 풀기 위한 장치인가
- MCP server를 toolset으로 붙이는 방식

#### 수업에서 강조할 포인트
- tool contract와 history 관리가 선명함
- “tool discovery metadata도 message history의 일부”라는 감각을 보여주기 좋음

---

### 4-3. LangChain / LangGraph
#### 먼저 볼 문서
- LangChain Agents
- Tools
- Context Engineering
- MCP
- LangGraph overview

#### 여기서 뽑아야 할 것
- create_agent가 어떤 수준의 high-level API인지
- tools는 어떤 callable abstraction인지
- middleware가 context / tool exposure / lifecycle에 어떻게 관여하는지
- MCP adapter는 어떤 방식으로 LangChain tool로 변환되는지
- LangChain과 LangGraph의 역할 분리가 무엇인지

#### 수업에서 강조할 포인트
- agent loop를 “model call ↔ tool execution”으로 정리해 둔 문서가 좋음
- 첫 번째 데모 프레임워크로 사용하기 쉬움

---

### 4-4. AutoGen
#### 먼저 볼 문서
- AutoGen overview
- Core
- Tools
- Extensions

#### 여기서 뽑아야 할 것
- AgentChat / Core / Extensions를 어떻게 나누는지
- tools를 어떤 모듈로 제공하는지
- built-in code executor는 어디서 실행되는지
- MCP workbench 같은 MCP 연결 abstraction이 있는지

#### 수업에서 강조할 포인트
- event-driven / actor model / extension 분리가 선명해서 비교용으로 좋음
- coding agent라기보다 “framework architecture”를 보기 좋다

---

### 4-5. Claude Agent SDK
#### 먼저 볼 문서
- Overview
- Permissions
- MCP
- Sessions
- Subagents

#### 여기서 뽑아야 할 것
- built-in tool surface가 무엇인지
- Claude Code와 동일한 어떤 기능을 SDK로 노출하는지
- permissions와 sessions가 runtime loop에 어떤 위치를 차지하는지
- MCP 연결은 어떤 흐름인지

#### 수업에서 강조할 포인트
- 제품(Claude Code)과 프레임워크(Claude Agent SDK)가 어떻게 연결되는지 보기 좋음
- “permission-aware agent runtime”이라는 관점이 강함

---

### 4-6. Google ADK
#### 먼저 볼 문서
- Get Started
- Tools / Integrations
- Runtime
- MCP / MCP tools

#### 여기서 뽑아야 할 것
- LlmAgent builder가 어떤 모양인지
- toolset / runtime / web UI / CLI / API server가 어떻게 나뉘는지
- MCP toolset이 ADK tool abstraction으로 어떻게 들어오는지
- multi-agent / graph workflow 쪽으로 얼마나 확장 가능한지

#### 수업에서 강조할 포인트
- “prompt + tool call에서 시작해 orchestration과 runtime으로 확장”되는 그림을 보여주기 좋음
- MCP integration 문서가 공식적으로 꽤 분명함

---

### 4-7. CrewAI
#### 먼저 볼 문서
- Agents
- Tools
- Flows
- Concepts overview

#### 여기서 뽑아야 할 것
- tools / MCP / apps / skills / knowledge를 어떻게 구분하는지
- flows가 어디까지 deterministic workflow를 담당하는지
- agent가 tool, memory, knowledge, structured output을 어떻게 조합하는지

#### 수업에서 강조할 포인트
- 용어 레이어를 분리해서 보여주기 좋음
- 이번 주차의 “tool / MCP / skill 층위 구분”과 잘 연결됨

---

## 5. 이번 챕터에서 프레임워크를 비교할 공통 축
API 이름보다 중요한 건 아래 축이다.

| 비교 축 | 볼 질문 |
|---|---|
| Tool declaration | Python function? class? decorator? toolset? |
| Tool schema | input/output contract가 어디서 정의되나 |
| Tool registry | tools가 어떤 객체나 컬렉션에 모이나 |
| Model binding | model 호출 직전에 tools가 어떻게 주입되나 |
| Runtime ownership | 누가 parse / validate / execute를 담당하나 |
| MCP entrypoint | MCP server를 붙일 때 어디에 연결하나 |
| Permission surface | 승인/허용/거부가 어디에 붙나 |
| Session/history | tool result가 어떤 message/history로 다시 들어가나 |

---

## 6. 이번 챕터의 데모 추천
이 챕터는 너무 복잡하게 시작하지 말고, **LangChain + OpenRouter** 조합으로 가볍게 시작하는 편이 좋다.

### 데모 목표
- 최소한의 코드로 “agent + tool + model” 구조를 보여주기
- tool을 프레임워크가 어떤 방식으로 model에 노출하는지 체감시키기
- 이후 2챕터에서 내부 구조를 벗겨내기 위한 바깥 인터페이스를 먼저 보여주기

### 예시 코드 (데모용)
> 이 코드는 “정확한 production snippet”이라기보다 수업용 최소 구조 예시다.

```python
import os
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI


@tool
def get_repo_summary(path: str) -> str:
    """지정한 경로의 저장소를 아주 짧게 요약한다."""
    return f"{path} 저장소: 데모용 요약 결과"


model = ChatOpenAI(
    model="openai/gpt-4.1-mini",
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

agent = create_agent(
    model=model,
    tools=[get_repo_summary],
    system_prompt=(
        "너는 개발 도우미다. "
        "필요하면 제공된 tool을 사용하고, 필요 없으면 바로 답해라."
    ),
)

result = agent.invoke({
    "messages": [
        {"role": "user", "content": "현재 프로젝트 요약해줘. ./my-repo 경로를 봐."}
    ]
})

print(result)
```

### 이 데모에서 꼭 짚을 것
- `@tool`이 붙는 순간 function이 plain function이 아니라 tool contract로 승격됨
- `create_agent(...)`에서 tools가 runtime 구성 요소로 들어감
- 사용자는 자연어를 입력하지만 내부에서는 model이 tool 사용 여부를 결정함
- 실제 execution은 framework/runtime 쪽에서 일어난다

---

## 7. 첫 챕터에서 보여주면 좋은 슬라이드 순서
1. 이번 주는 prompting 주차가 아니라 tool-using agent 주차다  
2. no-code/visual builder도 있지만 이번 주는 code-first를 본다  
3. AI agent framework는 결국 LLM + tools + runtime + history를 감싼다  
4. 주요 프레임워크 7개 비교 축 제시  
5. LangChain + OpenRouter 최소 demo  
6. “그럼 내부에서는 어떤 일이 일어나지?” 로 2챕터로 넘어가기  

---

## 8. 이 챕터에서 산출되어야 하는 것
- 참가자들이 “tool을 붙인 agent를 만든다”는 감각을 얻게 된다
- 프레임워크를 API 암기가 아니라 **tool surface를 노출하는 runtime**으로 보기 시작한다
- no-code/low-code와 code-first의 역할 차이를 이해한다
- 다음 챕터의 내부 구조 설명으로 자연스럽게 넘어갈 수 있다

---

## 9. 참고 레퍼런스
### Framework
- OpenAI Agents SDK: Agents / Tools / MCP
- PydanticAI: Tools / Message History / Advanced Tool Features / MCP
- LangChain: Agents / Tools / Context Engineering / MCP
- AutoGen: Overview / Core / Tools / Extensions
- Claude Agent SDK: Overview / Permissions / MCP / Sessions
- Google ADK: Get Started / Tools / Runtime / MCP
- CrewAI: Agents / Tools / Flows

### No-code / low-code
- OpenAI Agent Builder
- ChatGPT GPT Builder / Workspace Agents
- n8n AI Workflow Builder
- AutoGen Studio

## 10. 공식 문서 URL
### OpenAI Agents SDK
- https://openai.github.io/openai-agents-python/agents/
- https://openai.github.io/openai-agents-python/tools/
- https://openai.github.io/openai-agents-python/mcp/
- https://developers.openai.com/api/docs/guides/tools-connectors-mcp

### PydanticAI
- https://pydantic.dev/docs/ai/tools-toolsets/tools/
- https://pydantic.dev/docs/ai/tools-toolsets/tools-advanced/
- https://pydantic.dev/docs/ai/core-concepts/message-history/
- https://pydantic.dev/docs/ai/mcp/client/

### LangChain / LangGraph
- https://docs.langchain.com/oss/python/langchain/agents
- https://docs.langchain.com/oss/python/langchain/tools
- https://docs.langchain.com/oss/python/langchain/context-engineering
- https://docs.langchain.com/oss/python/langchain/mcp
- https://docs.langchain.com/oss/python/langgraph/overview

### AutoGen
- https://microsoft.github.io/autogen/stable/
- https://microsoft.github.io/autogen/stable//user-guide/core-user-guide/components/tools.html

### Claude Agent SDK
- https://code.claude.com/docs/en/agent-sdk/overview
- https://code.claude.com/docs/en/agent-sdk/permissions

### Google ADK
- https://adk.dev/
- https://adk.dev/get-started/
- https://adk.dev/tools/
- https://adk.dev/runtime/
- https://adk.dev/mcp/

### CrewAI
- https://docs.crewai.com/
- https://docs.crewai.com/en/concepts/agents
- https://docs.crewai.com/en/concepts/tools

### no-code / low-code
- https://developers.openai.com/api/docs/guides/agent-builder
- https://help.openai.com/en/articles/8554397-creating-and-editing-gpts
- https://docs.n8n.io/advanced-ai/ai-workflow-builder/
- https://microsoft.github.io/autogen/dev//user-guide/autogenstudio-user-guide/index.html
