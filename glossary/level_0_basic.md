# AI Agent Study Glossary: Level 0 Basic

> 상태: 본문 작성 완료  
> 범위: AI agent 스터디를 읽기 전에 먼저 잡아야 할 가장 기초 단어들

## 이 파일을 읽는 방법

각 항목은 아래 순서로 정리한다.

1. 한국어
2. 영어
3. 쉬운 정의
4. 실제 정의
5. 예시
6. 나온 위치
7. 어떤 맥락에서 나왔는지 / 왜 나왔는지

## 수록 용어

| 표제어 | 영어 | 왜 먼저 필요한가 |
|---|---|---|
| 인공지능 | AI | 전체 수업이 무엇을 다루는지 이해하는 출발점 |
| 모델 | Model | "모델이 무엇을 하는가"를 이해해야 runtime과 구분 가능 |
| 대규모 언어 모델 | LLM | Week 2의 출발점 |
| 프롬프트 | Prompt | Week 3 전체의 출발점 |
| 입력 | Input | 모델이 무엇을 받는지 이해하기 위한 최소 단위 |
| 출력 | Output | 모델이 무엇을 내보내는지 이해하기 위한 최소 단위 |
| 토큰 | Token | LLM이 문장을 어떻게 다루는지 설명할 때 필요 |
| 문맥 | Context | agent 품질과 prompting을 이해하는 핵심 전제 |
| 함수 | Function | function calling, 함수 실행 같은 표현을 읽기 위한 최소 단위 |
| API | API | 외부 서비스와 연결된다는 감각을 잡기 위해 필요 |
| 클라이언트 | Client | host app, MCP client 같은 표현을 읽기 위해 필요 |
| 서버 | Server | MCP server, provider server tool 구분을 위해 필요 |
| 프로토콜 | Protocol | MCP가 도구가 아니라 연결 규약이라는 점을 이해하기 위해 필요 |
| JSON | JSON | tool calling, structured output, schema를 읽기 위한 최소 형식 지식 |

## 상세

### 인공지능

- 한국어: 인공지능
- 영어: Artificial Intelligence, AI
- 쉬운 정의: 사람이 하던 생각하거나 판단하는 일을 컴퓨터가 어느 정도 대신하게 만든 기술 전체를 가리키는 말이다.
- 실제 정의: 규칙, 통계, 머신러닝, 딥러닝, LLM 같은 여러 방법을 포함하는 큰 범주의 기술이다. 이번 수업에서는 그중에서도 LLM과 AI agent를 중심으로 다룬다.
- 예시: 메일이 스팸인지 분류하거나, 질문에 답하는 챗봇을 만드는 것도 AI 활용의 예다.
- 나온 위치: `README.md`의 저장소 소개와 `week2/week2_notion_learning_note.md` 제목
- 맥락 / 왜 나왔는지: 수업이 "AI agent 구조 이해"를 다루기 때문에, 가장 바깥 큰 범주인 AI부터 잡아야 이후 LLM, tool, agent가 어디에 속하는지 헷갈리지 않는다.

### 모델

- 한국어: 모델
- 영어: Model
- 쉬운 정의: 입력을 받아서 어떤 답이나 예측을 만드는 계산기라고 보면 된다.
- 실제 정의: 데이터에서 패턴을 학습한 뒤, 새로운 입력에 대해 확률적 또는 규칙 기반 출력을 만드는 계산 구조다. 이번 수업에서는 특히 언어를 다루는 모델인 LLM을 주로 가리킨다.
- 예시: "서울의 수도는?" 같은 질문을 받고 답을 생성하는 언어 모델도 모델의 한 종류다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4. LLM mental model`, `6. 모델과 실행 주체는 다르다`
- 맥락 / 왜 나왔는지: agent를 이해하려면 먼저 모델이 "무엇을 직접 하고 무엇을 못 하는지"를 분리해야 하므로 가장 먼저 등장한다.

### 대규모 언어 모델

- 한국어: 대규모 언어 모델
- 영어: Large Language Model, LLM
- 쉬운 정의: 아주 많은 글을 읽고, 앞에 나온 말을 보고 다음 말을 이어 쓰도록 학습된 언어 모델이다.
- 실제 정의: 입력된 토큰 시퀀스를 바탕으로 다음 토큰의 확률을 계산하는 대규모 언어 모델이다. 수업에서는 agent의 중심 계산기이지만, 파일 수정이나 API 호출 같은 실제 실행 주체는 아니라고 설명한다.
- 예시: "오늘 서울 날씨 알려줘"라는 입력을 받으면, 다음에 올 말들을 이어 붙여 답변을 만든다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4. LLM mental model`, `19. 이번 주 개념 정리 한눈에 보기`
- 맥락 / 왜 나왔는지: Week 2 전체가 "모델은 다음 토큰을 계산하고, 실행은 runtime이 한다"는 감각을 잡는 데서 출발하기 때문에 핵심 전제 용어다.

### 프롬프트

- 한국어: 프롬프트
- 영어: Prompt
- 쉬운 정의: 모델에게 지금 무엇을 하라고 주는 입력 문장이나 입력 묶음이다.
- 실제 정의: 모델이 응답을 생성할 때 참고하는 지시, 문맥, 예시, 제약, 출력 형식 등의 입력 집합이다. Week 3에서는 프롬프트를 "말 잘 거는 기술"이 아니라 인터페이스 설계 문제로 본다.
- 예시: `아래 문서를 3줄로 요약하고, 핵심 키워드 3개를 같이 적어 줘.` 같은 문장이 프롬프트다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `0. 왜 이번 주에 Prompting을 다루는가`, `3. 프롬프트의 구조`
- 맥락 / 왜 나왔는지: Week 3 전체 주제가 prompting이므로, 이후 나오는 prompt layer, output contract, templating, caching의 출발점이 된다.

### 입력

- 한국어: 입력
- 영어: Input
- 쉬운 정의: 모델이나 시스템에 넣어 주는 정보다.
- 실제 정의: 사용자 요청, 시스템 지시문, 대화 기록, tool 결과처럼 모델이 현재 계산에 참고하도록 전달받는 데이터 전체를 뜻한다.
- 예시: `사용자 질문 + system 지시문 + 검색 결과`가 한 번의 모델 입력이 될 수 있다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4-1. 가장 단순한 설명`, `7. Context가 왜 중요한가`
- 맥락 / 왜 나왔는지: LLM이 입력을 보고 출력을 만든다는 가장 기본 흐름을 이해해야 context engineering이나 prompt design 이야기를 따라갈 수 있다.

### 출력

- 한국어: 출력
- 영어: Output
- 쉬운 정의: 모델이나 시스템이 바깥으로 내보내는 결과다.
- 실제 정의: 자연어 답변일 수도 있고, structured tool request일 수도 있다. Week 2에서는 모델 출력이 parser를 거쳐 실제 실행으로 연결된다고 설명한다.
- 예시: 모델 출력이 `서울은 오늘 흐리고 12도입니다.`일 수도 있고, `search_weather(city="Seoul")` 같은 요청일 수도 있다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4-1. 가장 단순한 설명`, `13. Model output / parsing layer`
- 맥락 / 왜 나왔는지: "모델은 말을 생성할 뿐이고, 실제 실행은 그 출력을 해석한 runtime이 한다"는 구조를 설명하려고 반복해서 나온다.

### 토큰

- 한국어: 토큰
- 영어: Token
- 쉬운 정의: 모델이 문장을 한 번에 통째로 읽는 대신, 잘게 나눠서 다루는 작은 조각이다.
- 실제 정의: 텍스트가 tokenizer를 거쳐 변환된 단위다. LLM은 토큰 시퀀스를 입력으로 받고 다음 토큰을 예측한다.
- 예시: `안녕하세요`라는 한 단어처럼 보여도 tokenizer로 보면 여러 토큰으로 나뉠 수 있다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4-1. 가장 단순한 설명`, `13-3. tokenizer와 output format은 다르다`
- 맥락 / 왜 나왔는지: "LLM은 글을 통째로 이해한다"는 느낌 대신, 실제로는 토큰 단위 계산이라는 점을 잡게 하려고 나온다.

### 문맥

- 한국어: 문맥
- 영어: Context
- 쉬운 정의: 모델이 지금 답할 때 눈앞에 놓여 있는 정보 묶음이다.
- 실제 정의: 사용자 입력, 시스템 지시문, 이전 대화, tool spec, tool result, 검색 결과, memory summary 등을 포함한 현재 입력 상태다. agent 품질은 이 context를 어떻게 구성하느냐에 크게 좌우된다.
- 예시: 같은 질문이라도 `이전 대화`, `검색 결과`, `출력 형식`이 같이 들어가면 답변이 달라질 수 있다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `7. Context가 왜 중요한가`, `week3/week3_notion_study_note.md`의 `지난주 recap: 모든 건 context`
- 맥락 / 왜 나왔는지: Week 2와 Week 3를 관통하는 공통 축이다. Week 2는 agent 구조를, Week 3는 prompt engineering을 모두 context 설계 문제로 연결한다.

### 함수

- 한국어: 함수
- 영어: Function
- 쉬운 정의: 어떤 일을 하도록 이름 붙여 둔 실행 단위다.
- 실제 정의: 입력을 받아 정해진 동작을 수행하고 결과를 돌려주는 코드 단위다. 수업에서는 function calling이라는 표현 때문에 자주 등장하며, 모델이 함수를 직접 실행하는 것이 아니라 함수 호출 요청을 표현한다고 설명한다.
- 예시: `search_docs(query="MCP")`처럼 문서를 검색하는 함수 하나를 생각하면 된다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `4-2. 자주 나오는 오해`, `5-1. 용어 프레이밍`
- 맥락 / 왜 나왔는지: "모델이 함수를 실행한다"는 흔한 오해를 풀기 위해 등장한다.

### API

- 한국어: API
- 영어: Application Programming Interface, API
- 쉬운 정의: 프로그램끼리 약속된 방식으로 서로 기능을 요청하고 결과를 주고받는 창구다.
- 실제 정의: 한 시스템이 다른 시스템의 기능이나 데이터를 호출하기 위한 인터페이스다. agent에서는 웹 검색, 이메일, DB, 외부 서비스 연결 같은 도구가 종종 API를 통해 동작한다.
- 예시: 우리 앱이 날씨 서비스 API에 `서울 날씨`를 요청하고 결과를 받아오는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `5. Tool use가 왜 필요한가`, `15-4. Remote MCP sequence`
- 맥락 / 왜 나왔는지: tool use가 왜 필요한지를 설명할 때 "모델 내부에 없는 최신 정보나 외부 기능"의 대표 사례로 API 호출이 나온다.

### 클라이언트

- 한국어: 클라이언트
- 영어: Client
- 쉬운 정의: 다른 시스템에 요청을 보내는 쪽이다.
- 실제 정의: host app이나 runtime처럼, provider API나 MCP server에 요청을 보내고 응답을 받아 사용하는 쪽을 뜻한다.
- 예시: 우리 로컬 앱이 OpenAI API에 요청을 보내면, 그 로컬 앱 쪽이 client다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `6. 모델과 실행 주체는 다르다`, `15. MCP low-level picture`
- 맥락 / 왜 나왔는지: client와 server를 구분해야 MCP client, host client, provider API 같은 구조를 헷갈리지 않고 읽을 수 있다.

### 서버

- 한국어: 서버
- 영어: Server
- 쉬운 정의: 요청을 받아 기능이나 데이터를 제공하는 쪽이다.
- 실제 정의: MCP server처럼 tool, resource, prompt를 제공하는 시스템일 수도 있고, provider 쪽 hosted server tool처럼 내부 실행 환경일 수도 있다.
- 예시: MCP 서버가 `문서 검색` 기능을 제공하고, host app이 그 서버에 요청을 보내는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `8-5. client-side tool과 provider/server-side tool은 다르다`, `15. MCP low-level picture`
- 맥락 / 왜 나왔는지: 이름에 `server`가 붙는다고 다 같은 위치가 아니라는 점을 분리해서 이해시키기 위해 등장한다.

### 프로토콜

- 한국어: 프로토콜
- 영어: Protocol
- 쉬운 정의: 서로 다른 시스템이 말이 통하게 하려고 정해 둔 약속이다.
- 실제 정의: 데이터 형식, 요청 방식, 응답 방식, capability negotiation 같은 통신 규약의 묶음이다. MCP를 이해할 때 특히 중요하다.
- 예시: HTTP도 프로토콜이고, MCP도 모델과 도구를 연결하는 프로토콜이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `5-1. 용어 프레이밍`, `15-1. 최소한 알아야 할 것`
- 맥락 / 왜 나왔는지: MCP가 "도구 하나"가 아니라 연결 규약이라는 점을 이해시키기 위해 꼭 필요한 바닥 개념이다.

### JSON

- 한국어: 제이슨
- 영어: JSON
- 쉬운 정의: 데이터를 키와 값 형태로 정리해서 주고받는 매우 흔한 형식이다.
- 실제 정의: 구조화된 데이터를 표현하는 텍스트 포맷이다. tool calling의 인자, output contract, schema 예시를 설명할 때 자주 사용된다.
- 예시: `{"query":"MCP", "top_k":3}` 같은 형태가 JSON이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `12-3. 아주 단순한 예시`, `13-2. parsing layer가 하는 일`
- 맥락 / 왜 나왔는지: 초심자가 schema, structured output, function calling 예시를 읽을 때 가장 먼저 부딪히는 형식이라서 0단계에 넣는다.

## 출처

- [week2_notion_learning_note.md](../week2/week2_notion_learning_note.md)
- [week3_notion_study_note.md](../week3/week3_notion_study_note.md)
