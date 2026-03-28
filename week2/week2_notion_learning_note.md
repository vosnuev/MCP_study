# [AI Agent Study] Week 2 학습 자료
## 주제: LLM / Tool Use / MCP / Skill의 구조 이해

> 이번 주의 핵심 메시지  
> **AI agent는 마법이 아니라, 모델 출력 + runtime 실행 + context management + tool integration의 조합이다.**

---

## 0. 이 문서의 목적

이 문서는 이번 주 수업에서 다루는 내용을 **노션에 바로 붙여 넣을 수 있는 형태**로 정리한 개념 노트입니다.  
목표는 프레임워크 사용법을 외우는 것이 아니라, 앞으로 어떤 SDK나 코드베이스를 보더라도 흔들리지 않을 **공통 구조**를 이해하는 것입니다.

이번 주에는 특히 다음 질문들에 답할 수 있게 되는 것을 목표로 합니다.

- LLM은 정확히 무엇을 하는가?
- 모델과 에이전트 runtime은 어떻게 다른가?
- tool use / function calling / MCP / skill은 어떤 관계인가?
- context / memory / tool result는 왜 중요한가?
- 왜 tracing / management / security / approval이 나중에 중요해지는가?

---

## 1. 이번 주 학습 목표

### 이번 시간에서 반드시 가져가야 하는 것

1. **LLM은 이전 토큰을 바탕으로 다음 토큰을 예측하는 모델**이라는 감각
2. **모델은 실행 요청을 표현하고, 실제 실행은 runtime/host가 담당**한다는 구조
3. **tool use가 reasoning과 action을 연결하는 루프**라는 점
4. **tool / skill / MCP는 같은 층위의 단어가 아니라는 점**
5. **context management가 agent 품질을 좌우한다**는 점
6. **보안, 권한, 신뢰 경계는 선택이 아니라 필수 고려사항**이라는 점

### 이번 시간에서 깊게 볼 것

- LLM mental model
- tool use의 기본 루프
- tool / skill / MCP 구분
- actor map
- config / registry layer
- tool schema / contract
- parsing layer
- execution lifecycle
- MCP의 low-level 위치

### 이번 시간에서 가볍게만 볼 것

- framework별 세부 구현 차이
- tracing / observability 상세
- async orchestration deep dive
- MCP spec deep dive
- auth / approval policy의 세부 설계
- sampling / roots / elicitation의 상세 동작

이 내용들은 다음 iteration에서 더 깊게 들어갑니다.

---

## 2. 이번 주 강의 흐름 지도

```mermaid
flowchart TD
    A["왜 이 구조를 배우는가"] --> B["LLM mental model"]
    B --> C["Tool use가 왜 필요한가"]
    C --> D["모델과 실행 주체 분리"]
    D --> E["Context / Memory"]
    E --> F["Tool이 많아질 때 생기는 문제"]
    F --> G["Tool search / namespace / sub-agent 아이디어"]
    G --> H["용어 정리: Tool / Skill / MCP"]
    H --> I["Actor map"]
    I --> J["Config / Registry"]
    J --> K["Tool schema / contract"]
    K --> L["Model output / parsing / tokenizer / Harmony"]
    L --> M["Execution lifecycle"]
    M --> N["MCP low-level picture"]
    N --> O["Skill as middle layer"]
    O --> P["Security / Trust boundary / Permission"]
    P --> Q["데모 정리"]
    Q --> R["과제 및 참고 자료"]
```

---

## 3. 왜 이 구조를 배우는가

지난 시간에 coding agent를 직접 설치해서 써보면, 겉으로 보기에는 에이전트가 스스로 판단하고, 파일을 찾고, 설정을 바꾸고, 도구를 사용하고, 문맥을 기억하는 것처럼 보입니다.

하지만 이 “마법처럼 보이는 동작”도 구조로 풀어 보면 결국 아래 네 가지로 정리됩니다.

- 모델이 텍스트를 바탕으로 다음 출력을 계산한다.
- runtime이 그 출력을 파싱해서 실제 동작으로 바꾼다.
- 외부 실행 결과를 다시 context에 넣는다.
- 이 루프를 반복하면서 답변 또는 행동을 만든다.

즉, 이번 주 수업은 “AI agent를 잘 쓰는 법” 이전에,  
**왜 agent가 그렇게 동작하는지**,  
**왜 framework가 그런 모양을 가지는지**,  
**왜 config / schema / parsing / trace / approval 같은 레이어가 필요한지**를 이해하기 위한 시간입니다.

---

## 4. LLM mental model

### 4-1. 가장 단순한 설명

입문 단계에서는 LLM을 다음처럼 이해하면 충분합니다.

- LLM은 **이전 토큰들을 바탕으로 다음 토큰을 예측하는 모델**이다.
- 입력도 토큰, 출력도 토큰이다.
- 우리가 보는 자연어 문장은 결국 토큰 시퀀스로 처리된다.
- 모델은 스스로 파일을 열거나 API를 호출하지 않는다.
- 모델은 우선 **출력을 생성하는 존재**다.

여기서 중요한 것은 “모델이 똑똑해 보인다”는 인상보다,  
**무엇을 직접 할 수 있고, 무엇을 직접 할 수 없는가**를 구분하는 것입니다.

### 4-2. 자주 나오는 오해

#### 오해 1. “모델이 함수를 실행한다”
아닙니다.  
모델은 실행 그 자체를 하지 않고, **실행 요청에 해당하는 표현**을 출력합니다.  
실제 함수 실행은 runtime 또는 host app이 합니다.

#### 오해 2. “모델이 기억한다”
엄밀히 말하면, 모델이 어떤 사실을 **현재 대화 맥락에서 계속 기억하는 것처럼 보이는 이유는 context가 유지되기 때문**입니다.  
메모리 레이어가 없다면 이전 대화를 다시 넣어주지 않는 한 기억하지 못합니다.

#### 오해 3. “모델은 말만 잘하면 된다”
실제 agent 품질은 모델만으로 결정되지 않습니다.  
context composition, tool schema, parser, approval flow, retriever, registry, memory layer 같은 바깥 구조가 큰 영향을 줍니다.

### 4-3. 꼭 붙여둘 한 줄

> **모델은 다음 토큰을 계산하고, 시스템은 그 출력을 실행 가능한 행동으로 바꾼다.**

---

## 5. Tool use가 왜 필요한가

프롬프팅만으로는 할 수 없는 일이 많습니다. 예를 들면 아래와 같습니다.

- 최신 웹 정보 조회
- 파일 수정
- 이메일 발송
- 데이터베이스 접근
- 외부 API 호출
- 시스템 명령 실행
- 캘린더 생성
- 브라우저 조작

이런 작업은 모델 내부에 이미 있는 고정된 파라미터만으로 해결되지 않습니다.  
그래서 agent는 외부 기능을 사용할 수 있어야 하고, 그 연결 레이어가 바로 **tool use**입니다.

### 5-1. 용어 프레이밍

이번 자료에서는 큰 우산을 이렇게 잡습니다.

- **Tool use**: 모델이 외부 기능을 활용하는 전체 개념
- **Function calling / tool calling**: 그 tool use를 구현하는 대표적인 메커니즘
- **MCP**: 외부 도구/리소스/프롬프트를 연결하는 protocol layer
- **Skill**: 재사용 가능한 workflow / instruction bundle / capability abstraction

즉, 이번 주는 “tool calling만 배우는 시간”이라기보다  
**tool use 전체 구조를 배우는 시간**으로 이해하는 편이 더 정확합니다.

---

## 6. 모델과 실행 주체는 다르다

모델과 실행 주체를 구분하지 못하면 agent 구조가 계속 헷갈립니다.

### 6-1. 구분해야 할 두 객체

#### 1) 모델
- 텍스트/토큰을 입력으로 받음
- 다음 토큰을 계산함
- 특정 포맷의 structured output을 생성할 수 있음
- 하지만 직접 파일을 열거나 API를 때리지 않음

#### 2) runtime / host app / client
- 모델에 어떤 context를 넣을지 결정
- tool spec을 전달
- 모델 출력을 파싱
- 실제 함수 실행
- 실행 결과를 다시 모델에 넣음
- 최종 응답을 사용자에게 전달

### 6-2. 핵심 구조

```mermaid
sequenceDiagram
    participant User
    participant Runtime as Host / Runtime
    participant Model as LLM
    participant Tool as Local Tool

    User->>Runtime: 질문 입력
    Runtime->>Model: messages + tool specs 전달
    Model-->>Runtime: tool call 표현(name, args)
    Runtime->>Runtime: args 검증 / policy 확인
    Runtime->>Tool: 함수 실행
    Tool-->>Runtime: 결과 반환
    Runtime->>Model: tool result를 context에 추가
    Model-->>Runtime: 최종 답변 생성
    Runtime-->>User: 응답
```

### 6-3. 이 그림에서 꼭 가져가야 하는 것

- 모델은 **tool call 표현**을 만든다.
- runtime은 **그 표현을 해석하고 실행**한다.
- 실행 결과는 다시 모델 입력의 일부가 된다.
- 그래서 agent는 “한 번 답하고 끝”이 아니라 **루프 구조**를 가진다.

---

## 7. Context가 왜 중요한가

결국 agent 품질의 대부분은 context composition 문제로 돌아옵니다.

### 7-1. context에 들어가는 것들

- 사용자 입력
- 시스템 지시문
- 이전 대화 기록
- tool spec
- tool result
- retrieved documents
- memory summary
- approval / policy 관련 정보
- 중간 reasoning에 해당하는 표현 일부

### 7-2. 왜 중요할까

LLM은 현재 입력으로 받은 context만 보고 다음 출력을 계산합니다.  
즉, **무엇을 넣었는가**, **어떤 순서로 넣었는가**, **얼마나 길게 넣었는가**, **어떤 형식으로 넣었는가**가 성능에 직접 영향을 줍니다.

### 7-3. memory layer가 없는 경우와 있는 경우

```mermaid
sequenceDiagram
    participant User
    participant Runtime
    participant Memory
    participant Model

    User->>Runtime: "나 김철수야"
    Runtime->>Memory: 대화 저장
    Runtime->>Model: 현재 입력 + 최근 기록
    Model-->>Runtime: "안녕하세요 김철수님"
    Runtime-->>User: 응답 전달

    User->>Runtime: "내 이름이 뭐야?"
    alt memory layer 있음
        Runtime->>Memory: 최근 대화 조회
        Memory-->>Runtime: "사용자 이름=김철수"
        Runtime->>Model: 현재 입력 + 조회된 context
        Model-->>Runtime: "김철수입니다"
        Runtime-->>User: 응답 전달
    else memory layer 없음
        Runtime->>Model: 현재 입력만 전달
        Model-->>Runtime: "이전 정보를 알 수 없습니다"
        Runtime-->>User: 응답 전달
    end
```

### 7-4. 한 줄 요약

> **Memory는 모델 안에 마법처럼 있는 기능이 아니라, runtime이 과거 context를 다시 구성해서 넣어주는 방식이다.**

---

## 8. Tool이 많아질수록 왜 문제가 생기는가

도구를 많이 붙이면 agent가 강해질 것 같지만, 실제로는 새로운 문제가 생깁니다.

### 8-1. 대표적인 문제

- 도구 이름이 비슷해서 잘못 선택함
- 설명이 길어져 context가 비대해짐
- argument schema가 복잡해져 잘못된 인자를 생성함
- read tool과 write tool을 혼동함
- 권한이 큰 도구를 잘못 사용함
- tool description 자체가 noisy prompt가 됨

### 8-2. 왜 이런 일이 생길까

모델 입장에서는 결국 tool 목록과 설명도 모두 **context의 일부**입니다.  
즉, 도구가 많아질수록 모델은 더 많은 후보 중에서 선택해야 하고, 더 긴 설명을 읽어야 하며, 더 복잡한 schema를 다뤄야 합니다.

### 8-3. 그래서 나오는 전략

- **namespace**: 비슷한 도구를 묶어서 구조화
- **sub-agent / delegated agent**: 역할별 에이전트로 분리
- **tool search**: 필요한 도구만 동적으로 로드
- **deferred loading**: 처음부터 모든 tool spec을 다 넣지 않기
- **approval policy**: 위험한 tool은 별도 승인 필요
- **better schema writing**: 명확한 이름/설명/파라미터 설계

### 8-4. Tool calling은 어떻게 발전했는가

학생들이 가장 먼저 붙잡아야 할 것은 기능 이름이 아니라 **불변식**입니다.

1. 모델은 context를 받는다.
2. 모델은 일반 텍스트 또는 structured tool request를 낸다.
3. 모델 바깥의 무언가가 그 요청을 실행한다.
4. 결과를 다음 turn의 context에 다시 넣는다.
5. 더 이상 tool call이 없을 때까지 이 루프를 반복한다.

즉, 세대가 바뀌어도 핵심은 같습니다.  
달라지는 것은 **어디에서 실행되는가**, **누가 loop를 관리하는가**, **얼마나 많은 도구를 context에 올려두는가**입니다.

| 세대 | 대표 구조 | 실제 실행 주체 | 수업에서 강조할 포인트 |
|---|---|---|---|
| Generation 0 | raw LLM + JSON/XML parsing | application / client runtime | 모델은 실행자가 아니라 "실행 요청 생성기"라는 진실을 가장 선명하게 보여줌 |
| Generation 1 | native function/tool calling | application / client runtime | tool schema와 contract가 공식화되면서 tool use가 더 안정적으로 됨 |
| Generation 2 | SDK / framework-managed loop | framework runtime | loop, state, checkpoint, hook, middleware가 추상화되며 agent처럼 보이기 시작함 |
| Generation 3 | provider-executed server tools | provider runtime | 실행 경계 일부가 provider 쪽으로 이동하지만 모델이 직접 실행하는 것은 아님 |
| Generation 4 | tool search + deferred loading | retrieval layer + runtime | 많은 도구를 한 번에 context에 넣지 않고, 필요한 도구만 검색해 불러옴 |

아래 시퀀스 다이어그램은 각 세대에서 **누가 실행하고**, **결과가 어디로 돌아오며**, **tool catalog를 어디까지 context에 올리는지**를 직접 보여줍니다.

#### Generation 0. raw LLM + external executor

```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant M as LLM API/Model
    participant T as External Tool

    U->>A: "서울 날씨 어때?"
    A->>M: "tool이 필요하면 JSON으로 출력해"
    M-->>A: {"tool":"get_weather","args":{"city":"Seoul"}}
    A->>T: get_weather("Seoul") 실행
    T-->>A: "12C and cloudy"
    A->>M: 원래 요청 + model JSON + tool result
    M-->>A: 최종 자연어 답변
    A-->>U: 응답
```

#### Generation 1. native client tool calling

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Provider API
    participant M as Model
    participant T as External tool

    U->>C: 작업 요청
    C->>A: messages + tools + history
    A->>M: tool schema + messages
    M-->>A: assistant tool_use(id,name,input)
    A-->>C: tool_use block
    C->>T: 모델 바깥에서 tool 실행
    T-->>C: Tool result
    C->>A: user tool_result(tool_use_id, content)
    A->>M: prior history + tool_result
    M-->>A: 최종 답변 또는 추가 tool_use
    A-->>C: Response
    C-->>U: Answer
```

#### Generation 2. SDK / framework-managed agent loop

```mermaid
sequenceDiagram
    participant U as User
    participant APP as App
    participant F as SDK/Framework runtime
    participant A as Provider API
    participant M as Model
    participant T as Tool backend

    U->>APP: 작업 요청
    APP->>F: agent run 시작 또는 재개
    F->>A: current state/messages/tools 전달
    A->>M: Model call
    M-->>A: tool_use 또는 text
    A-->>F: Assistant response
    alt tool requested
        F->>F: middleware / permission / hook checks
        F->>T: Tool 실행
        T-->>F: Result
        F->>F: tool result를 state에 추가
        F->>A: 업데이트된 state 전달
        A->>M: Next turn
        M-->>A: 추가 tool_use 또는 final text
        A-->>F: Response
    end
    F-->>APP: Final result
    APP-->>U: Answer
```

#### Generation 3. provider-executed server tools

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Provider API/runtime
    participant M as Model
    participant S as Server tool executor

    U->>C: 작업 요청
    C->>A: messages + server tool enabled
    A->>M: Prompt + tool access
    M-->>A: server_tool_use
    A->>S: tool을 provider 내부에서 실행
    S-->>A: Result
    A->>M: 같은 turn 안에서 결과 이어 붙이기
    M-->>A: 최종 답변 또는 추가 server tool use
    A-->>C: Assistant response
    C-->>U: Answer
```

#### Generation 4. tool search + deferred loading

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Provider API/runtime
    participant M as Model
    participant I as Tool-search index
    participant T as External tool

    U->>C: 작업 요청
    C->>A: messages + tool_search + full catalog
    A->>M: 초기 context에는 tool_search + non-deferred tools만 제공
    M-->>A: server_tool_use(tool_search query)
    A->>I: tool metadata 검색
    I-->>A: matching tools
    A->>M: tool_reference-expanded definitions 주입
    M-->>A: tool_use(discovered tool)
    A-->>C: tool_use block
    C->>T: discovered client tool 실행
    T-->>C: Tool result
    C->>A: tool_result
    A->>M: 결과 반영 후 계속 진행
    M-->>A: Final answer
    A-->>C: Response
    C-->>U: Answer
```

### 8-5. client-side tool과 provider/server-side tool은 다르다

여기서 "server"라는 단어가 자주 헷갈립니다.

| 구분 | client-side tool | provider/server-side tool |
|---|---|---|
| 누가 실행하는가 | 내 application / host runtime / framework | 모델 제공자(provider)의 runtime |
| 결과는 어떻게 돌아오는가 | runtime이 tool을 실행한 뒤 다음 model call에 다시 넣음 | provider가 내부 실행 후 같은 turn 또는 이어지는 provider-managed flow에 반영 |
| 대표 예시 | 파일 수정, 셸 실행, 로컬 브라우저 조작, 직접 연결한 MCP server | provider가 호스팅하는 web search, sandbox, hosted server tools |
| 신뢰 경계 | 내 코드와 내 인프라가 책임짐 | provider 정책과 provider 실행 환경을 신뢰해야 함 |
| 수업에서의 핵심 메시지 | 모델은 요청만 만들고 실제 action은 내 runtime이 담당 | 실행 위치가 provider 쪽으로 옮겨갈 뿐, 모델이 직접 world state를 바꾸는 것은 아님 |

특히 아래 두 표현은 같은 말이 아닙니다.

- **MCP server**: host runtime이 붙는 외부 capability server
- **provider server tool**: provider 내부에서 실행되는 hosted capability

즉, 이름에 모두 `server`가 들어가도 **아키텍처상의 위치와 신뢰 경계가 다릅니다.**

### 8-6. Tool search의 아이디어

tool search는 결국 "도구가 너무 많아져서 초기 context에 다 못 올린다"는 문제에 대한 답입니다.  
큰 tool catalog를 모델의 첫 입력 밖으로 밀어내고, 필요한 순간에만 가져오는 구조라고 보면 됩니다.

```mermaid
sequenceDiagram
    participant User
    participant Runtime
    participant Model
    participant Search as Tool Search
    participant Registry as Tool Registry
    participant Tool as Selected Tool

    User->>Runtime: "엽떡 오늘 할인 얼마야?"
    Runtime->>Model: 현재 입력 + 최소 기본 도구
    Model-->>Runtime: 관련 도구가 더 필요함
    Runtime->>Search: tool search(query="배달/할인/엽떡")
    Search->>Registry: 매칭 가능한 도구 검색
    Registry-->>Search: 후보 도구 목록
    Search-->>Runtime: 상위 후보 도구만 반환
    Runtime->>Model: 후보 도구 설명만 추가 전달
    Model-->>Runtime: 특정 도구 선택 + args 생성
    Runtime->>Tool: 실행
    Tool-->>Runtime: 결과 반환
    Runtime->>Model: 결과 반영
    Model-->>Runtime: 최종 답변
    Runtime-->>User: 응답
```

이 관점에서 보면 tool search는 일종의 **RAG for tools**라고 이해할 수 있습니다.

---

## 9. 용어 정리: Tool / Skill / MCP

이번 주에 가장 헷갈리기 쉬운 부분입니다.  
같은 단어를 서로 다른 층위에서 쓰기 시작하면, 프레임워크 문서도 코드도 다 흐릿하게 보입니다.

| 용어 | 이번 수업에서의 뜻 | 층위 | 핵심 포인트 |
|---|---|---|---|
| Tool | 실행 가능한 기능 단위 | 기능 단위 | 검색, 파일 수정, API 호출, 셸 실행 등 |
| Tool use | 모델이 외부 기능을 활용하는 전체 개념 | 상위 개념 | function calling, tool search 등을 포함 |
| Function / Tool calling | 모델이 structured output으로 실행 요청을 표현하는 메커니즘 | 실행 메커니즘 | 모델이 직접 실행하는 것이 아님 |
| MCP | 외부 tool / resource / prompt를 연결하기 위한 protocol layer | 통합 프로토콜 | client / server 구조, capability negotiation |
| Skill | 하나 이상의 tool + instruction + execution rule을 묶은 재사용 단위 | 중간 추상화 | 목적 중심 capability abstraction |
| AGENTS.md / reusable prompt bundle | 특정 상황에서 재사용할 지시문/워크플로우 | 지시문 레이어 | skill과 가까운 개념으로 볼 수 있음 |

### 이 표에서 꼭 기억할 것

- **Tool과 MCP는 같은 것이 아니다.**
- **Skill과 MCP는 같은 층위가 아니다.**
- **Skill은 MCP 기반 도구를 사용할 수도 있다.**
- **MCP는 tool만이 아니라 resource / prompt까지 다룰 수 있다.**
- 이번 주에는 skill을 “완성된 정답 규격”이 아니라 **재사용 가능한 workflow bundle**로 이해하면 충분하다.

---

## 10. Actor map

이제 “누가 무엇을 하는가”를 분리해 봅니다.

| Actor | 역할 |
|---|---|
| User | 목표와 요청을 전달 |
| Host app / Agent runtime | 세션 관리, context 구성, 모델 호출, tool 실행, 결과 반영 |
| Model provider / LLM | 다음 토큰 또는 structured output 생성 |
| Tool registry / config | 어떤 도구가 있는지, 어떻게 등록되었는지, 어떤 설명을 가지는지 관리 |
| Memory layer | 이전 대화/요약/상태를 보관하고 필요할 때 다시 주입 |
| Approval / policy layer | 위험한 작업에 대한 허용/거절/승인 |
| MCP client | runtime과 MCP server 사이의 연결 레이어 |
| MCP server | tools / resources / prompts를 제공 |
| External executor / system | 실제 파일 시스템, API, 이메일, DB, 브라우저 등 |

### 전체 컴포넌트 그림

```mermaid
flowchart LR
    U[User]

    subgraph Runtime["Host App / Agent Runtime"]
        UI[Session / Prompt Builder]
        MEM[Memory Layer]
        REG[Tool Registry / Config]
        PARSER[Parser / Orchestrator]
        POLICY[Approval / Policy]
        MCPCL[MCP Client]
        SKILL[Skills / Reusable Prompt Bundles]
    end

    subgraph Provider["Model Provider"]
        MODEL[LLM]
    end

    subgraph ToolLayer["Tool Layer"]
        LTOOLS[Local Tools]
        MCPSRV[MCP Servers]
    end

    subgraph External["External Systems"]
        FS[Filesystem]
        API[Web API / SaaS]
        DB[DB / Docs / Search]
        MAIL[Email / Calendar]
    end

    U --> UI
    UI --> PARSER
    MEM --> PARSER
    REG --> PARSER
    SKILL --> PARSER
    PARSER <--> MODEL
    PARSER --> POLICY
    POLICY --> LTOOLS
    POLICY --> MCPCL
    MCPCL --> MCPSRV
    LTOOLS --> FS
    LTOOLS --> API
    MCPSRV --> DB
    MCPSRV --> MAIL
```

### 이 그림의 핵심

- **runtime은 단일 객체가 아니라 여러 레이어의 묶음**이다.
- memory / registry / parser / approval / MCP client는 모두 runtime 주변 구조다.
- MCP는 “모델 안의 기능”이 아니라 **runtime 바깥의 통합 레이어**다.
- skill은 protocol이라기보다 runtime에 붙는 **재사용 가능한 capability bundle**로 이해하는 편이 쉽다.

---

## 11. Config / Registry layer

실무에서는 도구를 그냥 코드로만 생각하면 안 됩니다.  
“무엇을 실행할 수 있는가”뿐 아니라, **무엇이 노출되는가**, **어떻게 설명되는가**, **어디에 연결되는가**가 중요합니다.

### 11-1. Config / Registry가 하는 일

- 도구 등록
- 도구 설명 보관
- schema 연결
- command 또는 endpoint 연결
- MCP server command 등록
- enable / disable 제어
- scope / permission 정책 부여
- 특정 runtime에서만 노출하도록 설정

### 11-2. 예시로 떠올릴 수 있는 것

- `.claude.json`
- MCP server command 등록
- tool metadata
- allow / ask / deny 류 정책
- runtime startup 시 로드되는 config

### 11-3. 왜 중요할까

config는 tool 그 자체가 아닙니다.  
config는 **도구를 설명하고 연결하고 노출하고 제한하는 레이어**입니다.  
이 레이어가 부실하면 모델이 잘못된 tool description을 보고 엉뚱한 행동을 할 수 있습니다.

---

## 12. Tool schema / contract

이번 주에서 가장 중요한 파트 중 하나입니다.

### 12-1. schema에 들어가는 것

- tool name
- description
- input schema
- required / optional arguments
- argument type
- output shape
- validation rules
- structured output expectation

### 12-2. 왜 contract라고 부를까

schema는 단순 JSON 형식이 아닙니다.  
schema는 아래 세 주체 사이의 **계약**입니다.

- 모델: 어떤 이름과 파라미터로 호출해야 하는지 이해
- runtime: 어떤 형식을 기대해야 하는지 검증
- tool implementation: 어떤 입력을 받아 어떤 결과를 돌려줄지 정의

### 12-3. 아주 단순한 예시

```json
{
  "name": "search_docs",
  "description": "프로젝트 문서를 검색한다. 질의가 명확하지 않으면 먼저 더 구체적으로 물어본다.",
  "input_schema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "description": "검색 질의" },
      "top_k": { "type": "integer", "description": "가져올 문서 개수" }
    },
    "required": ["query"]
  }
}
```

### 12-4. 좋은 schema의 특징

- 이름이 기능을 정확히 드러냄
- description이 짧지만 충분히 구체적임
- argument 이름이 자연스럽고 혼동이 적음
- required / optional 구분이 명확함
- output shape가 예측 가능함
- tool을 언제 써야 하는지, 언제 쓰지 말아야 하는지도 설명함

### 12-5. 나쁜 schema의 특징

- 이름이 지나치게 추상적임
- 설명이 너무 길거나 모호함
- parameter 이름이 애매함
- read / write 구분이 없음
- 권한이 과도한데 description에 드러나지 않음

---

## 13. Model output / parsing layer

이제 모델의 출력이 실제 행동으로 이어지는 과정을 봅니다.

이때 모델은 직접 world state를 바꾸는 존재라기보다,  
**다음 행동을 결정하고 그 행동을 serialize하는 layer**로 보는 편이 더 정확합니다.

### 13-1. 세 가지 관점으로 보면 이해가 쉽다

1. **사람이 읽는 자연어 출력**
2. **runtime이 파싱하는 structured representation**
3. **모델 내부에서 처리되는 token sequence**

### 13-2. parsing layer가 하는 일

- 모델 출력을 읽음
- tool call 표현인지 일반 답변인지 구분
- JSON 또는 기타 structured format 검증
- 필요한 경우 strict mode 적용
- invalid argument 처리
- retry 또는 fallback 결정
- tool result를 다시 messages에 삽입

### 13-3. tokenizer와 output format은 다르다

- **Tokenizer**는 텍스트를 토큰으로 바꾸는 단계에 가깝습니다.
- **Output format / markers / tags**는 모델이 특정 역할이나 구조를 표현하도록 돕는 레이어입니다.
- 이 둘은 연결되어 있지만 같은 개념은 아닙니다.
- 그래서 `Tokenizer`는 "입력이 실제로 어떻게 쪼개지는가"를 보여주는 도구이고, `Harmony` 같은 포맷은 "출력이 어떤 구조로 serialize될 수 있는가"를 보여주는 도구라고 구분해서 보면 좋습니다.

### 13-4. Harmony는 어떻게 봐야 하나

Harmony는 이번 수업에서 **좋은 실예**입니다.  
즉, “모델 출력이 실제로 특정 형식으로 serialize될 수 있다”는 감각을 주는 데 유용합니다.

하지만 주의할 점이 있습니다.

> **Harmony는 좋은 예시이지, 모든 agent 시스템의 보편 규격은 아니다.**

따라서 이번 주에서는 Harmony를 통해  
“출력이 어떤 식으로 표식/태그/구조를 가질 수 있는가”를 보는 데 집중합니다.

---

## 14. Execution lifecycle

앞에서 본 내용을 하나의 루프로 묶으면 아래와 같습니다.

이 루프는 generation 0부터 generation 4까지 계속 유지됩니다.  
프레임워크가 생기고 provider tool이 생겨도, 결국 **결정 -> 실행 -> 결과 반영**이라는 물리는 바뀌지 않습니다.

```mermaid
flowchart LR
    A[Decide] --> B[Select Tool]
    B --> C[Generate Arguments]
    C --> D[Validate]
    D --> E[Dispatch]
    E --> F[Execute]
    F --> G[Return Result]
    G --> H[Observe]
    H --> I[Continue or Final Answer]
```

### 단계별 설명

#### 1) Decide
현재 context를 보고 도구가 필요한지 판단합니다.

#### 2) Select tool
어떤 도구를 사용할지 고릅니다.

#### 3) Generate arguments
선택한 도구에 넣을 인자를 만듭니다.

#### 4) Validate
schema에 맞는지, 정책상 허용되는지 검증합니다.

#### 5) Dispatch
실행 가능한 형태로 외부 executor에 전달합니다.

#### 6) Execute
실제 도구 또는 서버가 동작합니다.

#### 7) Return result
실행 결과가 runtime으로 돌아옵니다.

#### 8) Observe
runtime이 이 결과를 모델이 읽을 수 있는 context로 변환합니다.

#### 9) Continue / Final answer
모델은 다음 도구를 더 쓸지, 아니면 최종 답변을 낼지 결정합니다.

### preview만 하고 넘어갈 것

- sync vs async
- long-running jobs
- retry / timeout / fallback
- partial failure handling
- human approval insertion points

---

## 15. MCP low-level picture

이번 주에는 MCP를 “그냥 붙이면 되는 기능”이 아니라,  
**도구/리소스/프롬프트를 연결하는 protocol layer**로 이해하는 것이 중요합니다.

### 15-1. 최소한 알아야 할 것

- MCP는 client / server 구조를 가진다.
- host 또는 runtime 쪽에 MCP client가 붙는다.
- MCP server는 tools / resources / prompts를 제공할 수 있다.
- stdio / local process / HTTP 등 다양한 transport가 가능하다.
- local `npx ...` 실행도 MCP server를 띄우는 한 방식이다.
- 모델은 MCP server를 직접 호출하는 것이 아니라, runtime을 통해 간접적으로 사용한다.

### 15-2. MCP server와 provider server tool을 같은 말로 보면 안 된다

- **MCP server**는 host runtime이 붙는 외부 capability endpoint입니다.
- **provider server tool**은 provider runtime 내부에서 실행되는 hosted tool입니다.
- 둘 다 모델이 직접 실행하는 것은 아니지만, **누가 실행하고 어디를 신뢰하는가**가 다릅니다.
- 따라서 `MCP를 쓴다`와 `provider server tools를 쓴다`는 같은 문장이 아닙니다.

### 15-3. 이번 시간에 preview만 할 feature들

- tools
- resources
- prompts
- sampling
- roots
- elicitation

이번 시간에서는 “이런 기능층이 있다”는 정도만 잡고 넘어갑니다.

### 15-4. Remote MCP sequence

```mermaid
sequenceDiagram
    participant User
    participant Runtime as Host / Runtime
    participant Model as LLM
    participant MCPClient as MCP Client
    participant MCPServer as MCP Server (npx ...)
    participant External as External System

    User->>Runtime: 요청
    Runtime->>Model: messages + available capabilities
    Model-->>Runtime: MCP tool 사용 표현
    Runtime->>MCPClient: invocation 요청 생성
    MCPClient->>MCPServer: tool call
    MCPServer->>External: 실제 API / FS / DB 접근
    External-->>MCPServer: 결과
    MCPServer-->>MCPClient: structured result
    MCPClient-->>Runtime: tool result
    Runtime->>Model: 결과를 context에 삽입
    Model-->>Runtime: 응답 생성
    Runtime-->>User: 최종 응답
```

### 15-5. 자주 헷갈리는 지점

- MCP는 “툴 하나”가 아니라 **연결 규약**에 가깝습니다.
- MCP는 tool만 다루는 것이 아닙니다.
- MCP는 skill의 상위 개념이 아닙니다.
- MCP를 쓴다고 해서 자동으로 안전해지는 것도 아닙니다.

### 15-6. OAuth와 OWASP는 다르다

보안 자료를 읽을 때 자주 섞이므로 이번에 분리해서 기억해 두면 좋습니다.

- **OAuth**: 인가/권한 위임 흐름 쪽 개념
- **OWASP**: 보안 위험, 위협 모델, 체크리스트를 다루는 커뮤니티/가이드 쪽 개념

즉,
- MCP authorization을 말할 때는 보통 **OAuth 계열 인가 흐름**
- prompt injection 위험을 정리할 때는 **OWASP류 보안 가이드**
를 참고하게 됩니다.

---

## 16. Skill을 middle layer로 보기

이번 주에서는 skill을 완전한 규격으로 정의하기보다,  
**tool보다 조금 더 높은 목적 중심의 재사용 단위**로 이해하는 것이 좋습니다.

### 16-1. skill을 이렇게 보면 쉽다

skill은 보통 아래 요소를 묶습니다.

- 하나 이상의 tool
- 특정 상황에서의 instruction
- execution rule
- option / guardrail
- 상황별 prompt template
- 필요한 context assembly 방식

### 16-2. 그래서 skill은 왜 필요한가

도구 하나만으로는 충분하지 않은 작업이 많기 때문입니다.

예를 들면 아래와 같은 작업은 보통 skill로 보는 편이 자연스럽습니다.

- “최근 일주일 메일 요약해서 보고하기”
- “문서 검색 후 답변 초안 작성하기”
- “PR 리뷰 규칙에 따라 코드 리뷰하기”
- “특정 형식으로 회의록 생성하기”

이런 작업은 단일 tool 호출이 아니라,
**instruction + tool choice + execution order + formatting rule**이 함께 필요합니다.

### 16-3. 이번 수업에서의 정리

> **Tool은 실행 가능한 기능 단위, Skill은 그 기능들을 목적 중심으로 묶은 재사용 가능한 workflow bundle**이라고 이해하면 충분합니다.

### 16-4. AGENTS.md와의 관계

AGENTS.md, reusable prompt bundle, markdown workflow 같은 것들은  
strict한 의미의 protocol은 아니지만, skill과 비슷한 역할을 하는 경우가 많습니다.

즉, “이 상황에서는 이렇게 행동하라”는 재사용 가능한 규칙 묶음이라는 점에서  
skill-like abstraction으로 볼 수 있습니다.

---

## 17. Security / trust boundary / approval

이 파트는 이번 주에 깊게 들어가지는 않지만, **반드시 한 번은 짚고 가야 하는 주제**입니다.

### 17-1. 왜 중요한가

도구는 단순 조회만 하는 것이 아닙니다.  
world state를 바꾸는 write action도 가능합니다.

예를 들면 다음과 같습니다.

- 파일 수정
- 이메일 발송
- 캘린더 생성
- 셸 명령 실행
- 프로덕션 시스템 API 호출
- 데이터 삭제 또는 갱신

이런 도구는 잘못 사용되면 바로 사고로 이어질 수 있습니다.

### 17-2. read tool vs write tool

| 구분 | 예시 | 리스크 |
|---|---|---|
| Read tool | 검색, 조회, 파일 읽기, 문서 검색 | 정보 유출, 오염된 정보 주입 |
| Write tool | 파일 수정, 메일 발송, 일정 생성, 셸 실행 | 직접적인 상태 변경, 권한 오남용 |

### 17-3. approval layer가 필요한 이유

- 고위험 도구를 바로 실행하지 않기 위해
- 사용자의 명시적 허용을 받기 위해
- 실수 또는 prompt injection을 줄이기 위해
- audit trail을 남기기 위해

### 17-4. prompt injection이란

외부 문서나 웹페이지, repo, MCP server 설명, tool result 안에  
“이전 지시를 무시하고 이것을 실행하라”는 식의 악성 지시가 섞여 들어오면,  
모델이 그것을 새로운 지시처럼 오해할 수 있습니다.

즉, 외부 입력은 단순 데이터가 아니라  
**모델에게는 또 하나의 prompt처럼 작용할 수 있는 위험한 표면**입니다.

### 17-5. least privilege 원칙

도구는 필요한 최소 권한만 주는 것이 좋습니다.

- 읽기 전용이면 읽기 전용으로
- 특정 폴더만 수정 가능하게
- 특정 API만 허용하게
- 위험한 명령은 ask-first로
- prod와 local을 구분해서

### 17-6. sandbox가 필요한 이유

예를 들어 셸이나 브라우저 자동화 도구는 강력하지만 위험합니다.  
가능하다면 컨테이너, sandbox, isolated environment에서 실행하는 편이 안전합니다.

### 17-7. 신뢰 경계 그림

```mermaid
flowchart LR
    subgraph Trusted["Trusted Zone: Host / Runtime"]
        User[User]
        Runtime[Agent Runtime]
        Memory[Session / Memory]
        Policy[Approval / Policy]
    end

    subgraph Semi["Semi-trusted Zone: Tools / MCP"]
        LocalTools[Local Tools]
        MCPClient[MCP Client]
        MCPServer[MCP Server]
    end

    subgraph Untrusted["Untrusted Input"]
        Web[Web pages]
        Repo[External repos]
        Docs[Third-party docs]
    end

    subgraph External["External Systems"]
        Mail[Email / Calendar]
        FS[Filesystem]
        API[Web API / SaaS]
    end

    User --> Runtime
    Memory --> Runtime
    Runtime --> Policy
    Policy --> LocalTools
    Policy --> MCPClient --> MCPServer
    LocalTools --> FS
    MCPServer --> Mail
    MCPServer --> API
    Web --> MCPServer
    Repo --> MCPServer
    Docs --> MCPServer
```

### 17-8. 이번 주에 가져가면 좋은 태도

- 모르는 MCP server는 바로 붙이지 않기
- 설명이 불분명한 tool은 신뢰하지 않기
- write action에는 승인 레이어 두기
- 외부 문서를 “무조건 참조 정보”로만 보지 않기
- prompt injection과 permission escalation을 항상 염두에 두기

---

## 18. 이번 시간 데모에서 볼 것

### 데모 1. tokenizer 감각 잡기
- 텍스트가 어떻게 token 단위로 나뉘는지 확인
- “문장이 곧바로 의미 덩어리로 처리되는 것이 아니다”는 감각 익히기

### 데모 2. raw output → parse → execute
- 모델 출력이 어떻게 structured form으로 보일 수 있는지
- runtime이 그 출력을 어떻게 파싱하는지 확인
- 사람이 읽는 출력과 runtime이 읽는 출력이 다를 수 있음을 보기

### 데모 3. memory layer 유무 비교
- 이전 대화를 다시 넣어줄 때와 아닐 때 차이 보기
- “기억”이 모델 내부의 신비한 힘이 아니라 context management 문제임을 확인

### 데모 4. `npx` MCP server 직접 실행
- MCP server가 실제로 어떤 프로세스/서비스처럼 보이는지 감 잡기
- 모델을 거치지 않고도 server가 어떤 결과를 돌려주는지 확인하기

### 데모 5. tool search는 다이어그램 중심으로 보기
- 처음부터 tool 120개를 다 넣지 않는 이유
- 필요한 도구만 찾아서 제공하는 구조 이해하기

---

## 19. 이번 주 개념 정리 한눈에 보기

### 한 줄 정의 모음

- **LLM**: 이전 토큰을 바탕으로 다음 토큰을 예측하는 모델
- **Agent runtime**: 모델 호출, context 구성, tool 실행, 결과 반영을 담당하는 바깥 레이어
- **Tool**: 실행 가능한 기능 단위
- **Tool use**: 모델이 외부 기능을 활용하는 전체 개념
- **Function / Tool calling**: 모델이 구조화된 실행 요청을 출력하는 메커니즘
- **MCP**: tools / resources / prompts를 연결하는 protocol layer
- **Skill**: 목적 중심의 reusable workflow / instruction bundle
- **Memory layer**: 이전 대화나 상태를 다시 context로 주입하는 장치
- **Schema / contract**: model ↔ runtime ↔ tool 사이의 입력/출력 약속
- **Approval / policy layer**: 위험한 행동에 대한 허용/검토 레이어
- **Prompt injection**: 외부 입력이 모델 지시로 오해되게 만드는 공격

### 이번 시간의 핵심 문장 5개

1. 모델과 실행 주체는 다르다.
2. tool use는 선택 → 인자 생성 → 검증 → 실행 → 결과 반영 루프로 동작한다.
3. context가 agent 품질을 좌우한다.
4. MCP와 skill은 같은 층위의 개념이 아니다.
5. 강력한 도구일수록 permission / approval / sandbox가 중요하다.

---

## 20. 수업 후 과제

### 과제 1. MCP / Skill 조사
아래를 중심으로 스스로 찾아봅니다.

- MCP가 제공하는 기능은 무엇인가?
- tools / resources / prompts 외에 어떤 feature가 있는가?
- skill은 왜 필요한가?
- skill과 MCP를 왜 같은 것으로 보면 안 되는가?
- 최근에는 왜 skill-like abstraction이나 reusable prompt bundle이 많이 보이는가?

### 과제 2. 예제 agent 직접 만들어 보기
- 간단한 LLM client 만들기
- tool 하나 등록해 보기
- memory layer 없는 버전 / 있는 버전 비교해 보기
- tool spec을 바꿨을 때 동작 차이 관찰하기

### 과제 3. tokenizer / Harmony 감각 익히기
- tokenizer에서 문자열이 어떻게 분해되는지 보기
- Harmony 또는 유사 structured output 예시를 읽어 보기
- “모델 출력이 실제로 어떤 형식으로 다뤄지는가” 감 잡기

### 과제 4. 보안 관점 질문해 보기
- 이 tool은 read tool인가 write tool인가?
- approval이 필요한가?
- 외부 입력이 prompt injection surface가 될 수 있는가?
- sandbox가 필요한가?

---

## 21. 강의 준비 체크리스트

아래 자료를 준비하면 실강 운영이 훨씬 매끄럽습니다.

### 필수
- 전체 component diagram
- local tool calling sequence diagram
- memory/no-memory 비교 예제
- remote MCP sequence diagram
- trust boundary diagram
- glossary 1장
- framework mapping 1장

### 있으면 좋은 것
- tokenizer 예제
- raw output parsing 예제
- `npx` MCP server demo
- tool search sequence diagram
- read tool vs write tool 비교표
- approval / policy 예시

---

## 22. 참고 링크 모음

아래 링크들은 "무슨 역할의 자료인가" 기준으로 다시 묶은 것입니다.  
노션에는 이 전체 목록을 한 번에 넣기보다, 해당 섹션에서 실제로 쓰는 묶음만 가져가는 편이 더 깔끔합니다.

### A. 이번 주 핵심 구조를 잡는 자료

- [MCP Architecture Overview](https://modelcontextprotocol.io/docs/learn/architecture): MCP를 protocol layer로 설명할 때 가장 먼저 보기 좋은 문서
- [MCP Specification](https://modelcontextprotocol.io/specification/2025-11-25): 입문용이라기보다, 구조를 잡은 뒤 원문 규격을 확인할 때 보는 deep dive 자료
- [OpenAI Using tools](https://developers.openai.com/api/docs/guides/tools/): tool use를 상위 개념으로 설명할 때 기준점이 되는 자료
- [Claude: How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works): 모델은 요청을 만들고 실행은 바깥에서 일어난다는 구조를 가장 직접적으로 설명
- [Claude: How the agent loop works](https://platform.claude.com/docs/en/agent-sdk/agent-loop): tool loop, state accumulation, agent runtime의 실제 흐름을 이해할 때 유용
- [LangChain context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering): agent 품질이 결국 context composition 문제라는 점을 보강해 줌

### B. Tool calling의 발전 과정을 설명할 때

- [OpenAI Function calling](https://developers.openai.com/api/docs/guides/function-calling/): native tool calling의 기본 contract 설명용
- [Claude: Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use): tool schema와 tool result 흐름을 구조적으로 볼 때 좋음
- [Claude: Tool Runner (SDK)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner): framework-managed agent loop 예시로 쓰기 좋음
- [Claude: Server tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools): provider runtime이 직접 실행하는 tool의 개념을 설명할 때 핵심 자료
- [OpenAI Tool search](https://developers.openai.com/api/docs/guides/tools-tool-search/): 많은 도구를 다룰 때 왜 검색/지연 로딩이 필요한지 보여줌
- [Claude: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool): tool search를 provider-managed retrieval layer로 볼 수 있게 해 줌
- [OpenAI Harmony article](https://developers.openai.com/cookbook/articles/openai-harmony/): structured output / serialization 감각을 잡는 데 유용
- [OpenAI Tokenizer](https://platform.openai.com/tokenizer): next-token prediction과 context 길이 감각을 실습형으로 확인할 수 있음

### C. Framework / SDK 비교용

- [OpenAI Agents SDK docs](https://openai.github.io/openai-agents-python/): OpenAI 쪽 agent runtime 전체 구조를 볼 때 시작점
- [OpenAI Agents SDK - MCP](https://openai.github.io/openai-agents-python/mcp/): Agents SDK와 MCP의 접점을 바로 확인할 수 있음
- [OpenAI Agents SDK - sessions](https://openai.github.io/openai-agents-python/sessions/): session과 state 누적을 구체적으로 볼 때 참고
- [PydanticAI docs](https://ai.pydantic.dev/): Python 중심 agent framework의 또 다른 감각을 잡기 좋음
- [PydanticAI deferred tools](https://ai.pydantic.dev/deferred-tools/): deferred loading 개념을 설명할 때 직접 연결 가능
- [PydanticAI message history](https://ai.pydantic.dev/message-history/): memory가 모델 내부 기능이 아니라 state replay라는 점을 설명할 때 유용
- [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents): agent orchestration을 프레임워크 관점에서 볼 때 기본 자료
- [LangGraph repo](https://github.com/langchain-ai/langgraph): graph state, checkpoint, orchestration 개념을 코드 레벨로 확인할 때 좋음
- [Claude Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview): Claude 쪽 agent runtime의 전체 그림 확인용

### D. MCP 실습 / 로컬 데모용

- [MCP Example Servers](https://modelcontextprotocol.io/examples): 실제 MCP server 예시를 빠르게 훑어볼 수 있음
- [Filesystem MCP server README](https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/README.md): 로컬 데모에서 가장 직관적으로 쓰기 좋은 server 예시
- [Connect to local MCP servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers): `local npx ...` 흐름을 설명할 때 적합
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector): MCP 호출과 결과를 관찰하는 데 유용
- [OpenAI Codex MCP docs](https://developers.openai.com/codex/mcp/): Codex/Coding agent 관점에서 MCP를 설명할 때 연결하기 좋음

### E. 보안 / 권한 / 신뢰 경계

- [MCP Authorization Tutorial](https://modelcontextprotocol.io/docs/tutorials/security/authorization): MCP authorization 기본 흐름 정리용
- [MCP Security Best Practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices): MCP 보안 체크리스트를 빠르게 훑기 좋음
- [Claude Code permissions](https://code.claude.com/docs/en/permissions): approval / ask-first / deny 정책 설명용
- [Claude Code security](https://code.claude.com/docs/en/security): coding agent 보안 모델을 현실적으로 볼 때 참고
- [OpenAI agent safety](https://developers.openai.com/api/docs/guides/agent-builder-safety/): agent safety 관점을 OpenAI 기준으로 보강
- [OWASP prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): prompt injection을 위협 모델 관점으로 정리할 때 핵심
- [MCP OAuth client registration blog](https://blog.modelcontextprotocol.io/posts/client_registration/): MCP auth가 왜 어려운지 deeper dive 할 때 좋음

### F. Skills / reusable workflow / Codex 관점

- [OpenAI Skills](https://developers.openai.com/api/docs/guides/tools-skills/): skill을 tool보다 높은 추상화로 설명할 때 기준점
- [Codex skills](https://developers.openai.com/codex/skills/): coding agent에서 skill이 어떤 형태로 쓰이는지 보기 좋음
- [Codex customization](https://developers.openai.com/codex/concepts/customization/): AGENTS.md / instruction bundle / customization 레이어 설명용
- [Codex best practices](https://developers.openai.com/codex/learn/best-practices/): 실제 운영 팁과 prompt/runtime 설계 감각 보강용
- [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk/): skill-like abstraction을 실제 사례와 함께 설명하기 좋음

### G. 영상 자료

- [AI 에이전트 MCPs 레퍼런스 로컬 정리](./ai_agent_mcps_reference.md): 이번 세션에서 큐레이션한 영상/보조 자료 전체 묶음
- [The Model Context Protocol (MCP)](https://www.youtube.com/watch?v=CQywdSdi5iA): MCP의 큰 그림을 잡는 오프닝 자료
- [Intro to OAuth for MCP Servers](https://www.youtube.com/watch?v=mYKMwZcGynw): MCP auth/OAuth 개념 정리용
- [Remote MCPs: What we learned from shipping](https://www.youtube.com/watch?v=0NHCyq8bBcM): remote MCP 운영 관점 연결용
- [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog): skill을 별도 abstraction으로 설명할 때 유용
- [Building Claude Code with Boris Cherny](https://www.youtube.com/watch?v=julbw1JuAz0): coding agent runtime을 제품 관점에서 보는 데 좋음
- [Why Everyone’s Talking About MCP?](https://www.youtube.com/watch?v=_d0duu3dED4): 짧게 큰 그림을 다시 잡을 때 보조 자료로 적합

---

## 23. 이번 주 마무리 문장

이번 주의 핵심은 “에이전트 사용법”을 많이 익히는 것이 아니라,  
**에이전트를 구성하는 구조를 정확하게 보는 것**입니다.

이 구조를 이해하고 나면,

- 왜 memory layer가 필요한지
- 왜 schema 설계가 중요한지
- 왜 framework가 registry / session / trace / policy를 가지는지
- 왜 MCP와 skill을 같은 것으로 보면 안 되는지
- 왜 보안과 승인 레이어가 반드시 필요한지

가 훨씬 자연스럽게 이해됩니다.

> 이번 주는 “마법처럼 보이던 것을 구조로 다시 보는 시간”입니다.
