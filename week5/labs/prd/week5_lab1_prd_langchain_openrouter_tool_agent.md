# Lab 1 PRD
## LangChain + OpenRouter로 가장 단순한 Tool-Using Agent 만들기

---

## 1. 목적
이번 랩의 목적은 **가장 바깥쪽 개발자 경험(DX)** 을 먼저 보여주는 것이다.

참가자가 이 랩을 끝내면 최소한 아래를 체감해야 한다.

- tool을 프레임워크에 “붙인다”는 것이 실제로 어떤 코드인지
- LLM provider와 framework가 어떻게 연결되는지
- 사용자는 자연어만 말하지만, 내부에서는 tool surface가 model에게 제공된다는 점
- 다음 랩에서 다룰 내부 구조가 지금 본 데모 뒤에서 돌아간다는 점

---

## 2. 이번 랩에서 만들 것
가장 단순한 구조의 agent를 만든다.

- framework: LangChain
- model connection: OpenRouter
- local custom tool: 1~2개
- task: 간단한 repo summary / docs lookup / 계산 / mock API 조회 중 하나

---

## 3. 비목표
이번 랩에서는 아래를 깊게 다루지 않는다.

- tracing / observability
- memory layer 설계
- MCP 연결
- approvals / sandbox
- production-grade error handling

이 랩은 **tool을 붙인 minimal agent** 를 보여주는 것이 목적이다.

---

## 4. 사용자 시나리오
### 강사 시나리오
1. LangChain agent skeleton을 보여준다
2. local tool 하나를 정의한다
3. model provider를 OpenRouter로 연결한다
4. 자연어 질의를 던진다
5. agent가 tool을 사용할 수 있음을 보여준다
6. “겉에서는 이렇게 간단하지만, 내부에서는 더 많은 일이 일어난다”로 마무리한다

### 참가자 시나리오
- 예제 코드를 실행해본다
- tool description을 바꿔본다
- tool parameter 이름을 바꿔본다
- 어떤 설명이 더 잘 동작하는지 직접 본다

---

## 5. 핵심 학습 포인트
- tool declaration
- agent construction
- model binding
- tool surface exposure
- natural language request → tool usage 가능성

---

## 6. 준비물
- Python 3.10+
- uv 또는 pip
- OpenRouter API key
- LangChain / langchain-openai 설치
- `.env` 또는 shell env에 credential 세팅

---

## 7. 랩 구조
### Step 1. 환경 준비
- 가상환경 생성
- 패키지 설치
- API key 세팅

### Step 2. tool 정의
- 아주 작은 Python function 1개 또는 2개
- `@tool` 또는 동등한 방식으로 tool로 등록

### Step 3. model 연결
- OpenRouter base URL을 사용하는 OpenAI-compatible chat model 준비

### Step 4. agent 생성
- tools 리스트와 system prompt를 agent에 넣음

### Step 5. 실행
- 간단한 prompt를 던지고 결과 확인

### Step 6. 변형 실험
- tool description 짧게/길게 바꿔보기
- parameter 이름 추상적으로 바꿔보기
- 잘못 설계된 schema가 어떤 문제를 내는지 관찰

---

## 8. 출력물
- 실행 가능한 minimal example 코드
- tool definition 예시
- 한 번 성공한 실행 로그
- 설명 변경 전/후 비교 포인트 1~2개

---

## 9. 성공 기준
- agent가 tool을 최소 1번 사용하는 데 성공한다
- description / parameter naming이 결과에 영향을 준다는 점이 드러난다
- 참가자가 “tool을 붙이는 바깥 인터페이스”를 이해한다

---

## 10. 실패했을 때 보여주면 좋은 포인트
실패도 교육적으로 활용할 수 있다.

- tool description이 너무 모호해서 tool을 안 씀
- parameter 이름이 추상적이라 엉뚱한 인자를 만듦
- 모델이 바로 답변하고 tool을 안 쓰는 경우
- OpenRouter credential / base_url 문제

실패했을 때는 “그래서 schema / description / runtime이 중요하다”로 연결하면 된다.

---

## 11. 후속 연결
이 랩이 끝나면 자연스럽게 다음 질문으로 넘어간다.

> “지금은 한 줄로 `tools=[...]` 넣었는데, 그 내부에서는 실제로 무슨 일이 일어나지?”

그 질문이 바로 Lab 2 / Chapter 2로 이어진다.
