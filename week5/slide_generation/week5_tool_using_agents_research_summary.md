# Week 5 기획 정리 메모
## Tool-Using AI Agents / Tool Calling / MCP 중심 브레인스토밍 정리본

> 이 문서는 새로운 구성안을 추가로 제안하기 위한 문서가 아니라,  
> 이번 주차 관련해서 말로 풀어낸 아이디어를 **층위별 / 결정사항별 / 후보별**로 다시 정리한 작업 메모다.
>
> 음성 인식 과정에서 섞여 나온 `MSP / MCPI / MSP 서버` 표기는 모두 **MCP (Model Context Protocol)** 로 통일했다.
> 마찬가지로 일부 프레임워크/제품 이름은 발화 기준으로는 애매해서, **확정 / 후보 / 확인 필요**로 분리해 적었다.

---

## 0. 이 정리의 목적

이번 정리의 목적은 아래 두 가지다.

1. 이번 주차의 **초점이 어디로 이동했는지**를 먼저 고정한다.
2. 그 초점을 기준으로, 이번 주에 다룰 내용이 **어떤 레이어로 나뉘는지**, 그리고 **어떤 프레임워크 / 제품 / 프로토콜 문서**를 참고하면 되는지 한 번에 보이게 만든다.

즉, 지금 단계에서 필요한 건:
- 디코 공지 최종본 만들기
- 예쁜 목차 확정하기
- 과제 문구까지 문장형으로 마감하기

가 아니라,

**“이번 주차를 실제로 어떤 관점으로 진행할지”를 기술적으로 정리해 두는 것**이다.

---

## 1. 이번 주차 초점의 재설정

### 1-1. 원래 프레이밍
처음에는 이번 주를 크게 보면 `context engineering`으로 읽을 수 있다는 생각이 있었음.

### 1-2. 지금 바뀐 프레이밍
하지만 지금 메인 포커스는 그보다 더 좁고 명확하게 잡는 것이 맞다는 판단.

핵심은 다음과 같음.

- 이번 주는 **프롬프트를 잘 쓰는 법**을 규정하는 주차가 아님
- 이번 주는 **컨텍스트 엔지니어링 전체**를 넓게 훑는 주차도 아님
- 이번 주는 **실제로 tool-using AI agent를 만들 때**
  - 툴을 어떻게 제공하는지
  - 프레임워크가 이를 어떤 구조로 감싸는지
  - 내부에서 어떤 공통 패턴으로 동작하는지
  - MCP가 어느 레이어에 붙는지
  를 보는 주차로 가는 것이 맞음

즉, umbrella concept로 보면 context engineering이 맞더라도,
**실제 수업의 중심축은 “tool-using AI agents / tool calling internals / MCP attachment”** 쪽으로 맞추는 것이 현재 의도에 더 가깝다.

---

## 2. 이번 주차를 관통하는 핵심 질문

이번 주차를 한 문장으로 요약하면:

> **AI agent를 만드는 입장에서, tool use가 실제 프레임워크 안에서 어떤 구조로 구현되고, MCP가 그 구조 어디에 어떻게 꽂히는가를 본다.**

조금 더 풀면 아래 질문들이 핵심이다.

1. AI agent를 만들 때 툴은 어떤 식으로 제공되는가?
2. tool calling 내부에서는 실제로 어떤 일이 발생하는가?
3. 이 과정은 프레임워크마다 어떻게 구현이 다른가?
4. MCP server / MCP client / protocol layer는 어디에 위치하는가?
5. 실제 제품 수준의 coding agent들은 이 MCP 레이어를 어떻게 사용하고 있는가?
6. 최종적으로는 우리가 직접 MCP 서버를 만들고, 이를 agent/coding agent에 붙일 수 있는가?

---

## 3. 이번 주차의 기반 전제: Week 2와의 연결

이번 주차는 완전히 새 주제가 아니라, Week 2에서 이미 잡아둔 구조를
**프레임워크 내부 / 구현 / 제품 레벨**로 확장하는 성격이다.

기반 전제는 다음과 같다.

- LLM은 직접 툴을 실행하지 않는다
- LLM은 실행 요청에 해당하는 구조화된 표현을 만든다
- 외부 runtime / framework / client 가 이를 파싱해서 실제 실행한다
- 실행 결과는 다시 context로 들어간다
- 즉 AI agent는 모델 하나가 아니라,
  **모델 출력 + runtime 실행 + context 관리 + tool integration**의 조합이다

이번 주에는 이걸 개념 설명으로만 끝내지 않고,
**실제 AI agent framework와 coding agent 안에서 이 구조가 어디에 숨어 있는지** 보는 쪽으로 진행하려는 것임.

---

## 4. 이번 주차에서 보고 싶은 전체 그림

현재 머릿속 그림은 대략 아래 구조로 정리할 수 있음.

```text
[User / Task]
      ↓
[AI Agent Framework / Runtime]
      ↓
[LLM Model]
      ↕
[Tool Registry / Tool Definition / Config Layer]
      ↕
[Local Tools / External Tools / MCP Client]
      ↕
[MCP Server]
      ↕
[External System / API / Files / DB / SaaS]
```

이 관점에서 중요한 건:

- LLM은 가운데에서 **출력만** 생성
- 그 바깥의 framework/runtime이:
  - tool definition을 모으고
  - model에게 제공하고
  - tool invocation을 파싱하고
  - 실행하고
  - 결과를 다시 넣어줌
- MCP는 이 중에서도
  **tool / resource / prompt를 표준 방식으로 노출하는 protocol layer**
  로 봐야 함

---

## 5. 이번 주차를 구성하는 4개의 큰 내용 블록

현재 발화 기준으로 정리하면, 이번 주차는 크게 **4개의 본문 블록**으로 나뉨.

---

### Block 1. AI agent를 만들 때 툴을 어떻게 제공하는가
가장 먼저 보여줄 층위는 **“AI agent를 만드는 사람의 입장”** 이다.

여기서는 다음을 봄.

- LLM 모델을 외부에서 끌어다 쓴다
- 그 위에 AI agent framework/runtime이 감싼다
- 그 바깥에서 tool definition / registry / config / execution layer가 붙는다
- AI agent를 만들 때 툴을 어떤 식으로 정의하고 제공하는지 본다

즉, **tool use의 바깥쪽 인터페이스**부터 본다는 것.

#### 이 블록에서 하려는 데모
- 가장 먼저는 **가벼운 AI agent demo**
- 프레임워크는 현재 기준으로 **LangChain**
- 모델 연결은 **OpenRouter**
- 여기서 실제로:
  - agent를 만들고
  - tool을 정의하고
  - 붙이고
  - 간단하게 돌려보는 예시
  를 보여주려는 생각

#### 이 블록의 목적
- “AI agent 만들 때 tool을 준다”는 것이 감으로 어떤 모습인지 먼저 보여주기
- 추상적인 내부 구조로 들어가기 전에, **겉에서 보이는 개발자 경험(DX)** 을 먼저 보여주기

---

### Block 2. 내부에서는 어떤 일이 일어나는가
첫 번째 블록이 “겉에서 어떻게 쓰는가”였다면,
두 번째 블록은 **“그 뒤에서 무슨 일이 일어나는가”** 를 보는 파트다.

여기서 중요한 건 특정 프레임워크 사용법이 아니라,
프레임워크를 벗겨냈을 때 남는 **공통 패턴(common pattern)** 을 보는 것.

#### 보고 싶은 공통 패턴
대략 다음과 같은 흐름을 보는 것에 가깝다.

```text
tool definition
→ schema / metadata
→ registry
→ model call
→ tool invocation output
→ parsing
→ validation
→ dispatch
→ execution
→ result injection
→ next model step
```

#### 이 블록의 목적
- 각 프레임워크가 마법처럼 보이는 걸 걷어내기
- “결국 framework는 이 공통 패턴을 구현해 둔 것”이라는 감각을 잡기
- tool calling을 프레임워크 API가 아니라 **runtime loop**로 이해하기

#### 이 블록에서 하고 싶은 데모
- 가능하면 **프레임워크 없이**
- 아주 얇은 직접 코드로
- 각 부분이 실제로 무슨 일을 하는지 보여주기
- 즉, “framework abstraction이 없는 상태의 최소 구현”을 보여주기

이 부분은 실제로 수업에서 꽤 중요함.
왜냐하면 프레임워크 문서를 보면 agent가 너무 마법처럼 보이는데,
직접 작은 코드로 짜 보면 결국
- tool spec 만들고
- 모델에 넣고
- model output 파싱하고
- 실제 함수 실행하고
- 결과를 다시 넣는
구조라는 걸 바로 확인할 수 있기 때문.

---

### Block 3. MCP는 무엇이고, 어떤 기능과 구조를 가지는가
세 번째 블록은 **MCP 자체를 조금 더 정면으로 보는 블록**이다.

여기서 목표는 “MCP 서버를 agent에 붙이는 법”만 보는 것이 아니라,
**MCP라는 protocol layer 자체가 무엇을 제공하는가** 를 보는 것.

#### 여기서 다룰 핵심
- MCP server와 MCP client는 무엇인가
- 둘은 각자 어느 레이어에 위치하는가
- protocol 상 어떤 작업들이 일어나는가
- MCP 서버는 어떤 기능들을 제공할 수 있는가
- 왜 negotiation/capability 관점이 필요한가

#### 특히 분리해서 보고 싶은 MCP server 쪽 기능
발화 기준으로는 “3개 기능”을 따로따로 보자는 의도가 강했음.
현재 공식 문서 기준으로는 MCP 서버가 제공하는 주요 server capability는 다음 3가지다.

- **Tools**
- **Resources**
- **Prompts**

즉, 이 세 가지를 각각 따로 보여주고,
그 뒤에 “이걸 합쳐서 하나의 MCP 서버를 만든다”는 느낌으로 가는 흐름.

#### 이 블록에서 하고 싶은 구현 방향
- MCP server 쪽은 **Python SDK** 중심
- 가능하면 **uv** 기반으로 간단하게 보여주기
- 필요하면 TypeScript SDK도 같이 보되, Python이 메인

#### 이 블록에서 같이 보여주고 싶은 도구
- **MCP Inspector**
- **Postman의 MCP request / MCP server 테스트 기능**
- 예전에 했던 것처럼 `npx`나 직접 실행 방식으로 서버가 어떤 응답을 주는지도 함께 보기

즉, “MCP 서버가 실제로 어떻게 보여지는가 / 어떻게 디버깅하는가 / 어떻게 capability를 확인하는가”를 도구까지 포함해서 보여주고 싶은 것.

---

### Block 4. 그러면 이 MCP를 실제 agent / product에 어떻게 붙이는가
네 번째 블록은 세 번째 블록의 자연스러운 연장선.

즉,
- MCP가 무엇인지
- server/client가 어디 있는지
- 기능이 무엇인지
를 봤으면,

그 다음에는 실제로
**“이걸 agent에 꽂을 때 어느 오브젝트에 어떤 정보가 들어가고, 어떤 레이어에 붙는가”**
를 봐야 한다는 생각.

#### 여기서 다루려는 것
- 에이전트 만들 때 MCP를 실제로 어디에 정의하는가
- framework 안에서 MCP client가 어느 위치에 들어가는가
- MCP server가 제공한 정보가 tool registry / model context / execution layer에 어떻게 들어가는가
- 각 프레임워크 혹은 제품은 이걸 어떤 식으로 구현했는가

즉, 세 번째 블록이 MCP 문서/스펙/SDK 관점이었다면,
네 번째 블록은 **프레임워크 / 제품 통합 관점**이다.

---

## 6. 이번 주차의 랩/데모 구성 (현재 브레인스토밍 기준)

발화 기준으로 정리하면, 현재 랩/데모는 대략 아래 흐름으로 생각 중임.

---

### Lab 1. 간단한 AI agent 만들기
#### 목적
- 가장 바깥쪽 개발자 경험부터 보여주기
- “tool을 agent에 준다”는 것이 실제로 어떤 코드인지 보여주기

#### 현재 생각 중인 조합
- **LangChain**
- **OpenRouter**
- 간단한 tool을 붙인 최소 agent demo

#### 여기서 보여줄 것
- agent definition
- tool definition
- model 연결
- 실제 invocation 흐름

---

### Lab 2. 프레임워크 없이 내부 구조 직접 보기
#### 목적
- tool calling 내부 공통 패턴을 직접 관찰하기
- framework abstraction을 벗겨내기

#### 현재 의도
- 프레임워크 없이
- 아주 얇은 직접 코드 작성
- 각 부분이 무슨 역할을 하는지 보여주기

#### 여기서 보여줄 것
- tool spec이 어떻게 생기는지
- model output이 어떤 식으로 나오는지
- parsing / validation / dispatch / execution / result injection이 어떻게 돌아가는지

---

### Lab 3. MCP server 자체를 만들고/디버깅해 보기
#### 목적
- MCP server가 실제로 어떤 기능을 제공하는지 확인
- MCP server를 직접 만들기 위한 최소 단위 이해

#### 현재 의도
- Python SDK + uv 기반으로 MCP server demo
- tools / resources / prompts를 개별적으로 보여주기
- capability 측면에서 확인하기
- Inspector / Postman 등으로 디버깅/테스트하기

#### 같이 보여줄 것
- `npx` 혹은 직접 실행으로 서버 띄워보기
- tool discovery / capability 확인
- Postman에서 MCP request 날려보기
- Inspector에서 테스트해보기

---

### Lab 4. MCP를 실제 agent/product에 붙여 보기
#### 목적
- Lab 3에서 만든/본 MCP server가
  실제 agent 쪽 레이어 어디로 들어가는지 보여주기

#### 여기서 보여줄 것
- MCP client가 framework/product 안에 어디에 위치하는지
- config / registry / tool layer / model context에 어떤 정보가 들어가는지
- 실제 coding agent가 MCP를 어떤 식으로 노출하는지

#### 메모
발화 흐름상 이 부분은 순수 “랩”이라기보다
**code walkthrough + integration walkthrough** 에 가까움.

---

## 7. 이번 주차의 핵심 구조: “framework”와 “product”를 구분해서 보기

발화에서 계속 나온 중요한 포인트는,
모든 걸 같은 층위에서 보지 말아야 한다는 것.

즉, 아래 둘은 다른 층위다.

### A. AI agent를 만들기 위한 프레임워크 / toolkit
예시:
- OpenAI Agents SDK
- PydanticAI
- LangChain / LangGraph
- AutoGen
- CrewAI
- Google ADK
- Claude Agent SDK

### B. 그 프레임워크/도구를 사용해 만들어졌거나, 완성형으로 제공되는 coding agent / product
예시:
- Codex CLI
- Claude Code
- OpenCode
- goose
- Cline
- Gemini CLI
- OpenHands
- Hermes Agent
- OpenClaw

즉,
- 앞의 A는 **agent를 만드는 쪽**
- 뒤의 B는 **이미 만들어진 실제 제품/유스케이스 쪽**
으로 봐야 한다는 것.

이번 주차에서 하고 싶은 건 이 둘을 섞지 않고,
**프레임워크 레벨의 구현**과 **실제 제품 레벨의 활용 사례**를 나눠서 보는 것이다.

---

## 8. 프레임워크 케이스 스터디 후보 정리

여기서는 “실제로 agent를 만드는 사람” 기준으로 볼 후보들.

아래는 현재 발화에서 나온 이름들을 정리한 것.

---

### 8-1. 우선순위 높음
이쪽은 지금 생각상 실제로 수업에서 다룰 가능성이 높은 쪽.

#### OpenAI Agents SDK
- tool / handoff / session / MCP integration을 공식적으로 제공
- “tool calling runtime”을 보기 좋은 대표 예시
- OpenAI 문서/예제와 연결하기 좋음

#### PydanticAI
- Python function tool / typed tool / message history / deferred tool 쪽이 강점
- tool approval / external execution / message history 관리 보기 좋음
- “tool contract + runtime continuation” 보여주기 좋음

#### LangChain / LangGraph
- agent / tool / middleware / context engineering / loop 구조를 보기 좋음
- 첫 번째 demo framework로도 사용 가능
- 다만 너무 넓게 벌어지지 않도록 조절 필요

---

### 8-2. 추가 검토할 프레임워크
이쪽은 괜찮은 후보지만 실제 수업 포함 여부는 조절 가능.

#### AutoGen
- multi-agent / tools / event-driven system 관점에서 볼 수 있음
- “프레임워크가 tool을 어떤 구조로 보나”의 비교 사례로 적합

#### CrewAI
- agent / tools / flows 관점의 비교용 후보
- tool, memory, knowledge, structured outputs를 함께 보는 프레임워크

#### Google ADK
- prompt + tool call → multi-agent orchestration → runtime/deploy 로 이어지는 구성이 명확
- 공식 문서 구조상 비교용 케이스로 쓰기 좋음

#### Claude Agent SDK
- Claude Code에서 쓰는 agent loop / tools / context management를 SDK로 꺼낸 형태
- “제품과 프레임워크의 연결 사례”로 보기 좋음

---

### 8-3. 발화상 이름이 애매해 확인이 필요한 후보
음성 인식상 이름이 불명확했던 것들.

#### “큐라이”
- 발화상 `큐라이`로 들렸으나 정확한 프레임워크명이 애매함
- `CrewAI`를 의미했을 가능성도 있고 별도 프레임워크를 의미했을 가능성도 있음
- 최종 반영 전 이름 확인 필요

#### “헤르메스 에이전트”
- 현재 기준으로는 **Nous Research의 Hermes Agent** 를 의미하는 것으로 보임
- 다만 성격상 순수 “agent framework”보다는 **실제 agent product / system** 쪽에 더 가까움

#### “오픈 클로 / 클로브 / open claw”
- 현재 기준으로는 **OpenClaw** 를 가리키는 것으로 보임
- 이쪽도 순수 framework보다는 제품/플랫폼 성격이 강함

---

## 9. 실제 제품 / coding agent 케이스 스터디 후보 정리

이쪽은 “이미 만들어져 있고, 실제 유스케이스가 보이는 것들”이다.

즉, 이론보다 **실제 제품이 MCP와 tool layer를 어떻게 쓰는지**를 보기 위한 케이스 스터디.

---

### 9-1. 핵심 coding agent 후보

#### Codex CLI
- 로컬 터미널에서 동작하는 OpenAI coding agent
- config / skill / MCP / plugin / AGENTS.md 레이어를 함께 보기 좋음
- “실제 coding agent는 MCP를 어디에 꽂는가” 보기 좋은 사례

#### Claude Code
- 공식 소스 전체가 공개된 형태는 아니지만
- product 문서가 잘 되어 있음
- MCP / permissions / settings / subagents / approval 등을 비교하기 좋음

#### OpenCode
- 오픈소스 coding agent
- config / agents / skills / mcp-servers 문서가 정리되어 있음
- local/remote MCP가 built-in tool 옆에 붙는 사례로 보기 좋음

#### goose
- MCP extension 생태계가 잘 보이는 제품
- 보안, 권한, extension 중심으로 보기 좋음

#### Cline
- editor/terminal 기반 coding agent
- MCP marketplace / adding servers / remote transport / build-your-own MCP 흐름이 잘 보임

#### Gemini CLI
- 오픈소스 terminal agent
- repo 안에서 MCP server 관련 문서가 존재
- coding agent 제품 레벨의 MCP 소비자 사례로 보기 좋음

---

### 9-2. 확장 케이스 스터디 후보

#### OpenHands
- coding/action agent 제품군으로 분류 가능
- CLI/SDK/Cloud/Enterprise 제품화 레이어를 함께 볼 수 있음
- MCP/skills를 별도 제품 가이드로 제공

#### Hermes Agent
- self-improving / persistent / skills/memory 중심 agent
- 순수 coding agent라기보다는 더 넓은 open-source agent product 사례

#### OpenClaw
- coding agent라기보다는 broader agent system / assistant 성격
- 제품 사례나 ecosystem case로는 흥미롭지만,
  이번 주차 범위에 꼭 넣을지는 별도 판단 필요

---

## 10. 이번 주차에서 “프레임워크별로 볼 때” 공통적으로 묻고 싶은 질문

이번 주차에서 프레임워크/제품을 보여줄 때는
“이 라이브러리 사용법” 자체보다,
아래 질문으로 통일해서 보면 좋겠다는 의도.

### 공통 질문 목록
1. 툴은 어떻게 정의되는가?
2. tool metadata / schema는 어디서 만들어지는가?
3. tool registry는 어떤 형태로 존재하는가?
4. model call 직전에 툴 정보는 어떻게 주입되는가?
5. model output의 tool invocation은 어디서 파싱되는가?
6. validation / approval / permission은 어디서 처리되는가?
7. 실제 실행(dispatch/execution)은 어느 레이어가 맡는가?
8. tool result는 어떤 형태로 다시 model context로 들어가는가?
9. MCP를 붙일 수 있다면 어떤 방식으로 붙는가?
10. local tool / custom tool / MCP tool / built-in tool은 어떻게 구분되는가?

즉, **프레임워크를 API 튜토리얼처럼 보는 게 아니라, 공통 질문으로 분해해서 보는 것**이 이번 주차의 목적에 맞다.

---

## 11. MCP 관련해서 이번 주차에 반드시 보고 싶은 것

이번 주에 MCP는 단순히 “붙이는 법”이 아니라,
**그 자체로 한 블록**으로 보려는 의도가 분명함.

정리하면, MCP 쪽 핵심 포인트는 아래와 같다.

### 11-1. MCP 자체 이해
- MCP가 무엇인지
- 왜 등장했는지
- tool / resource / prompt를 어떻게 노출하는지
- server/client가 어떻게 구분되는지

### 11-2. MCP server capability 이해
이번 주에는 특히 server capability를 개별적으로 보려는 의도가 있음.

- Tools
- Resources
- Prompts

즉, “MCP 서버가 그냥 tool 묶음”이 아니라,
context와 instruction까지 제공하는 구조라는 점을 봐야 한다는 것.

### 11-3. MCP client vs MCP server
- 둘이 어디에 위치하는가
- 누가 initialize를 보내고
- 누가 discovery를 하고
- 실제 tool call은 누가 변환해서 보내는가

### 11-4. MCP protocol / lifecycle / negotiation
- capability negotiation
- discovery
- invocation
- debugging/testing
- transport 개념
- stdio/local 실행과 remote/HTTP 류 차이

### 11-5. MCP를 실제 agent에 붙이는 레이어
- framework 안 어디로 들어가는가
- product에서는 config로 어떻게 노출되는가
- model context에 도구가 어떤 식으로 보이는가

---

## 12. MCP 구현/실습 관련해서 떠올린 구체 아이디어

이번 주차에서 MCP는 설명만 하고 끝내기보다,
**직접 손으로 만져보는 파트**가 중요하다고 보고 있음.

### 현재 생각 중인 구현 흐름
1. Python SDK 기반으로 최소 MCP server 만들기
2. capability를 하나씩 따로 보여주기
   - tools
   - resources
   - prompts
3. Inspector / Postman 등으로 직접 확인하기
4. 이걸 다시 agent/product에 붙이기

### 왜 이 흐름이 좋은가
- MCP 문서를 읽기 전에 “실제로 어떤 객체인가”를 보게 됨
- capability가 각각 어떤 역할인지 분리해서 보게 됨
- build / test / debug / attach 의 흐름이 연결됨

### 추가로 떠올린 도구
- MCP Inspector
- Postman MCP request / server testing
- 예전에 했던 것처럼 `npx` 실행으로 raw response 보기
- Python SDK 메인 + TypeScript SDK 보조 비교

---

## 13. “MCP 서버를 직접 만들어보자”는 최종 목적

이번 주차의 끝단 목적은 결국 여기로 수렴함.

> **직접 MCP server를 만들고, 이걸 AI agent 또는 coding agent에 붙여 본다.**

즉, 이 주차는:
- tool calling 개념을 아는 데서 끝나는 게 아니라
- framework 내부 동작을 감 잡고
- MCP 구조를 이해하고
- 최종적으로 직접 붙여보는 것
까지를 목표로 한다는 것.

현재로서는 과제 방향도 이것과 크게 다르지 않음.

### 현재 과제 방향(발화 기준)
- 실제로 사용 가능할 법한 MCP server 하나 만들기
- 이를 coding agent에 붙여보기
- “붙었을 때 어디에 어떤 정보가 들어가는지”까지 같이 보기

즉, 과제는 여전히
**build + attach**
쪽이 핵심이다.

---

## 14. 이번 주차에서 products를 보여줘야 하는 이유

중간에 추가로 떠오른 중요한 포인트가 하나 더 있었음.

프레임워크만 보면 “agent를 만드는 사람”의 관점은 보이는데,
정작 많은 사람들이 가장 많이 접하는 건
**이미 만들어진 coding agent 제품들**이다.

그래서 이번 주차는 단순 프레임워크 주차가 아니라,
**실제 제품들이 MCP/tool layer를 어떻게 쓰는지**도 함께 보는 것이 더 유용하다는 생각.

### 이 관점에서 보고 싶은 것
- Codex CLI는 MCP를 어디에 설정하는가
- Claude Code는 permission/MCP를 어떻게 취급하는가
- OpenCode는 MCP tools를 built-in tools와 어떻게 합치는가
- goose는 extension 생태계로 MCP를 어떻게 흡수하는가
- Cline은 MCP를 add/build/marketplace 형태로 어떻게 노출하는가
- Gemini CLI는 MCP server를 어떤 방식으로 연결하는가

즉, “프레임워크를 통해 agent를 만든다”와
“이미 만들어진 agent product는 내부에서 어떻게 tool layer를 소비한다”를
같이 보여주는 쪽이 더 교육적이라는 것.

---

## 15. 이번 주차에 들어갈 수 있는 참고/사례성 토픽

### 15-1. PlayMCP
발화상 `playmcp`도 사례로 보여주자는 아이디어가 있었음.

이건 기술 강의의 본론이라기보다,
**MCP를 플랫폼/서비스 형태로 제품화하려는 시도**의 예시로 넣을 수 있음.

### 15-2. Postman
Postman은 단순 API 테스트 도구가 아니라,
현재는 MCP requests, MCP server 생성/테스트, local/remote MCP server 흐름까지 제공하므로
**MCP 디버깅 / 테스트 툴 체인** 사례로 넣기 좋음.

### 15-3. Inspector
Inspector는 MCP server를 만들 때 거의 정석에 가까운 디버깅 도구이므로,
이건 실습 쪽에서 거의 확정으로 보는 게 좋음.

---

## 16. 이번 주차에 맞는 “현재 제목 감각”

이 정리는 새 제목 제안 문서가 아니지만,
현재 발화 흐름만 놓고 보면 제목 감각은 분명해졌음.

현재 의도에 맞는 제목 감각은 아래와 비슷함.

- Tool Calling Deep Dive
- Tool-Using AI Agents
- Tool Calling Internals and MCP
- AI Agent Frameworks: How Tool Use Actually Works
- MCP Server를 만들고 Agent에 붙이기

반대로 지금은 덜 맞는 제목:
- Prompting Deep Dive
- Context Engineering 전체론

이 둘은 umbrella 개념으로는 맞지만,
**이번 주차 메인 집중점**과는 조금 다름.

---

## 17. 현재 기준 “결정된 것 / 거의 결정된 것 / 아직 열려 있는 것”

### 17-1. 결정된 것
- 이번 주 초점은 broad context engineering이 아니라 **tool-using AI agents** 쪽
- 핵심은 **tool calling 내부 구조 / framework internals / MCP attachment**
- Week 2 recap이 전제가 됨
- MCP는 한 블록으로 별도 다룸
- 최종 방향은 **MCP server를 직접 만들고 agent에 붙이는 것**

### 17-2. 거의 결정된 것
- 첫 데모는 LangChain + OpenRouter 조합이 유력
- 내부 구조는 framework 없이 직접 코드로 한 번 보여주기
- MCP 구현은 Python SDK 중심
- Inspector / Postman / 직접 실행 흐름을 같이 보여주기
- 실제 coding agent product 사례도 포함하기

### 17-3. 아직 열려 있는 것
- 프레임워크를 몇 개까지 볼지
- LangChain 외에 어떤 framework를 실제 코드 수준으로 열어볼지
- AutoGen / CrewAI / Google ADK를 어디까지 포함할지
- Claude Code처럼 OSS가 아닌 product는 어느 깊이까지 볼지
- Hermes Agent / OpenClaw 같은 제품성 사례를 넣을지
- TypeScript SDK를 얼마나 같이 보여줄지
- PlayMCP를 case study로 어느 정도 비중으로 다룰지

---

## 18. 최종적으로 이 정리를 바탕으로 나중에 나올 문서들

이 정리는 지금 단계에서 “브레인스토밍 정리본”이고,
이걸 기반으로 다음 단계 문서들을 따로 만들 수 있음.

1. **최종 수업 목차**
2. **디스코드 공지용 문안**
3. **랩 운영 순서표**
4. **과제 공지문**
5. **레퍼런스 모음**
6. **실제 발표 자료 슬라이드 구조**

지금은 그 직전 단계로서,
이 문서는 **말한 내용들을 구조화한 기술 메모**라고 보면 된다.

---

## 19. 공식 문서 / 레퍼런스 묶음
아래는 이번 정리를 뒷받침하는 **공식 문서 / 공식 저장소 중심 레퍼런스**다.  
“이번 주차에 거론된 이름들이 실제로 무엇을 제공하는지”를 확인하기 위한 용도로 붙여둠.

---

### 19-1. MCP 공식 문서 / 스펙 / SDK
- MCP Specification  
  https://modelcontextprotocol.io/specification/2025-11-25
- MCP Basic Overview  
  https://modelcontextprotocol.io/specification/2025-11-25/basic
- MCP Lifecycle  
  https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle
- MCP Tools  
  https://modelcontextprotocol.io/specification/2025-11-25/server/tools
- MCP Resources  
  https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- MCP Authorization  
  https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization
- MCP Security Best Practices  
  https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- MCP SDKs  
  https://modelcontextprotocol.io/docs/sdk
- MCP Python SDK  
  https://github.com/modelcontextprotocol/python-sdk
- MCP TypeScript SDK  
  https://github.com/modelcontextprotocol/typescript-sdk
- Build an MCP Server  
  https://modelcontextprotocol.io/docs/develop/build-server
- Build an MCP Client  
  https://modelcontextprotocol.io/docs/develop/build-client
- MCP Inspector  
  https://modelcontextprotocol.io/docs/tools/inspector
- MCP Architecture Overview  
  https://modelcontextprotocol.io/docs/learn/architecture

---

### 19-2. OpenAI 관련
- OpenAI Function Calling Guide  
  https://developers.openai.com/api/docs/guides/function-calling
- OpenAI Using Tools  
  https://developers.openai.com/api/docs/guides/tools
- OpenAI MCP and Connectors  
  https://developers.openai.com/api/docs/guides/tools-connectors-mcp
- OpenAI Agents SDK (Python)  
  https://openai.github.io/openai-agents-python/
- OpenAI Agents SDK - Agent / tools / MCP  
  https://openai.github.io/openai-agents-python/agents/  
  https://openai.github.io/openai-agents-python/tools/  
  https://openai.github.io/openai-agents-python/mcp/
- Codex CLI  
  https://developers.openai.com/codex/cli
- Codex CLI Features  
  https://developers.openai.com/codex/cli/features
- Codex Config Basics  
  https://developers.openai.com/codex/config-basic
- Codex MCP  
  https://developers.openai.com/codex/mcp
- Codex Skills  
  https://developers.openai.com/codex/skills
- Codex Plugins  
  https://developers.openai.com/codex/plugins
- OpenAI Harmony  
  https://developers.openai.com/cookbook/articles/openai-harmony

---

### 19-3. Anthropic / Claude 관련
- Claude Tool Use  
  https://docs.anthropic.com/en/docs/build-with-claude/tool-use
- Claude MCP 개요  
  https://docs.anthropic.com/en/docs/agents-and-tools/mcp
- Claude Remote MCP Servers  
  https://docs.anthropic.com/en/docs/agents-and-tools/remote-mcp-servers
- Claude Agent SDK Overview  
  https://docs.anthropic.com/en/docs/claude-code/sdk
- Claude Code Overview  
  https://docs.anthropic.com/en/docs/claude-code/overview
- Claude Code MCP  
  https://docs.anthropic.com/en/docs/claude-code/mcp
- Claude Code Permissions  
  https://code.claude.com/docs/en/permissions
- Claude Code Settings  
  https://docs.anthropic.com/en/docs/claude-code/settings
- Claude Code Subagents  
  https://docs.anthropic.com/en/docs/claude-code/sub-agents

---

### 19-4. LangChain / LangGraph / PydanticAI
- LangChain Agents  
  https://docs.langchain.com/oss/python/langchain/agents
- LangChain Tools  
  https://docs.langchain.com/oss/python/langchain/tools
- LangChain Context Engineering  
  https://docs.langchain.com/oss/python/langchain/context-engineering
- LangChain Context Overview  
  https://docs.langchain.com/oss/python/concepts/context
- PydanticAI Overview  
  https://pydantic.dev/docs/ai/overview/
- PydanticAI Function Tools  
  https://pydantic.dev/docs/ai/tools-toolsets/tools/
- PydanticAI Deferred Tools  
  https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
- PydanticAI Messages / History  
  https://pydantic.dev/docs/ai/core-concepts/message-history/
- PydanticAI MCP Overview / Client / Server  
  https://pydantic.dev/docs/ai/

---

### 19-5. 추가 agent frameworks
- AutoGen Stable Docs  
  https://microsoft.github.io/autogen/stable/
- AutoGen Tools  
  https://microsoft.github.io/autogen/stable//user-guide/core-user-guide/components/tools.html
- CrewAI Docs  
  https://docs.crewai.com/
- CrewAI Tools  
  https://docs.crewai.com/en/concepts/tools
- CrewAI Agents  
  https://docs.crewai.com/en/concepts/agents
- Google ADK  
  https://google.github.io/adk-docs/
- Google ADK Get Started  
  https://google.github.io/adk-docs/get-started/
- Google ADK Tools  
  https://google.github.io/adk-docs/tools/
- Google ADK Runtime  
  https://google.github.io/adk-docs/runtime/

---

### 19-6. 실제 coding agent / product 사례
- OpenCode Intro  
  https://opencode.ai/docs/
- OpenCode Agents  
  https://opencode.ai/docs/agents/
- OpenCode Tools  
  https://opencode.ai/docs/tools/
- OpenCode MCP Servers  
  https://opencode.ai/docs/mcp-servers/
- OpenCode Skills  
  https://opencode.ai/docs/skills/
- goose  
  https://goose-docs.ai/
- goose GitHub MCP Extension  
  https://goose-docs.ai/docs/mcp/github-mcp
- goose Context7 MCP Extension  
  https://goose-docs.ai/docs/mcp/context7-mcp/
- Cline Docs Home  
  https://docs.cline.bot/home
- Cline MCP Overview  
  https://docs.cline.bot/mcp/mcp-overview
- Cline Adding & Configuring Servers  
  https://docs.cline.bot/mcp/adding-and-configuring-servers
- Cline Remote Server  
  https://docs.cline.bot/mcp/connecting-to-a-remote-server
- Cline MCP Transport  
  https://docs.cline.bot/mcp/mcp-transport-mechanisms
- Cline MCP Marketplace  
  https://docs.cline.bot/mcp/mcp-marketplace
- Gemini CLI Repo  
  https://github.com/google-gemini/gemini-cli
- Gemini CLI MCP Server Doc  
  https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md
- GitHub MCP Server install guide for Gemini CLI  
  https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-gemini-cli.md
- OpenHands Docs  
  https://docs.all-hands.dev/
- OpenHands About / Agents  
  https://docs.all-hands.dev/modules/usage/about  
  https://docs.all-hands.dev/modules/usage/agents
- Hermes Agent  
  https://hermes-agent.nousresearch.com/  
  https://github.com/nousresearch/hermes-agent
- OpenClaw  
  https://openclaw.ai/  
  https://github.com/openclaw/openclaw

---

### 19-7. MCP 테스트 / 디버깅 / 플랫폼 사례
- Postman MCP Requests  
  https://learning.postman.com/docs/postman-ai/mcp-requests/overview
- Postman MCP Servers Overview  
  https://learning.postman.com/docs/postman-ai/mcp-servers/overview
- Postman MCP Server for AI Agents  
  https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/overview
- Postman Remote MCP Server  
  https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/postman-mcp-remote-server
- Postman Local MCP Server  
  https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/postman-mcp-local-server
- Postman MCP Product Page  
  https://www.postman.com/product/mcp-server/
- Postman 공식 MCP 서버 목록 / catalog  
  https://www.postman.com/getmcp/official-mcp-server-list/overview
- Kakao PlayMCP / Toolbox  
  https://www.kakaocorp.com/page/detail/11817  
  https://www.kakaocorp.com/page/detail/11865?lang=ENG

---

## 20. 이 정리의 한 줄 요약

이번 주차는:

> **“prompting”이나 broad context engineering 전체를 설명하는 회차가 아니라,  
> tool-using AI agents를 만들 때 프레임워크가 tool calling을 어떻게 구현하고, MCP가 그 구조에 어디에 붙는지를 실제 코드/제품/프로토콜 레벨에서 보는 회차**  
> 로 정리할 수 있다.

그리고 그 끝은 여전히:

> **직접 MCP server를 만들고 agent / coding agent에 붙여보기**

로 잡혀 있다.
