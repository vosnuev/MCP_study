# Week 5 - Chapter 3
## MCP는 무엇이고, 어떤 기능과 구조를 가지는가

## 1. 이 챕터의 역할

1챕터와 2챕터가 "tool-using agent를 만드는 쪽" 을 다뤘다면, 3챕터는 MCP 자체를 정면으로 다룬다.

이번 챕터에서 꼭 분리해야 하는 것은 아래 둘이다.

- tool calling: 모델이 실행 의도를 표현하고 runtime이 실행하는 메커니즘
- MCP: tools/resources/prompts를 client-server 프로토콜로 노출하는 통합 레이어

이 둘을 섞으면 수업이 금방 흐려진다.

---

## 2. 시작 질문

이 챕터는 아래 질문으로 시작하면 좋다.

> tool calling이랑 MCP가 뭐가 다른데요?

### 짧은 답

- tool calling은 "행동 메커니즘" 이다
- MCP는 "통합 프로토콜" 이다

### 더 정확한 답

- tool calling은 MCP 없이도 가능하다
- MCP는 tool calling보다 넓다
- MCP는 tools뿐 아니라 resources, prompts, capability negotiation, lifecycle, transport 같은 문제도 다룬다

---

## 3. Tool Calling vs MCP 비교표

| 항목 | Tool Calling | MCP |
|---|---|---|
| 정체 | 모델의 실행 요청 메커니즘 | 외부 capability 연결용 protocol layer |
| 최소 구성 | model output + parser + executor | host + MCP client + server + transport |
| local function만으로 가능? | 가능 | 굳이 필요 없음 |
| tools 외 다른 것 포함? | 보통 아님 | 포함: resources, prompts |
| lifecycle negotiation 포함? | 보통 아님 | 포함 |
| transport 개념이 중심인가? | 보통 아님 | 예 |
| 대표 질문 | 모델이 어떻게 tool을 호출하게 되지? | 외부 capability를 어떻게 표준 방식으로 붙이지? |

---

## 4. 왜 MCP가 필요한가

local Python function tool만 생각하면 tool calling으로 충분해 보인다.

하지만 실제 제품/조직 환경에서는 아래 문제가 생긴다.

- 도구를 여러 app/product/framework에서 재사용하고 싶다
- 도구뿐 아니라 읽기 전용 resource도 표준 방식으로 노출하고 싶다
- tool discovery를 매번 bespoke integration으로 만들고 싶지 않다
- remote/local transport를 바꿔가며 연결하고 싶다
- host/product가 capability를 구조적으로 이해하길 원한다

MCP는 이 문제를 protocol layer로 정리하려는 시도다.

---

## 5. Actor map

```mermaid
flowchart LR
    U[User]
    H[Host App / Coding Agent]
    C[MCP Client]
    S[MCP Server]
    X[External System / API / Files / DB]

    U --> H
    H --> C
    C --> S
    S --> X
```

### 각 actor의 역할

| Actor | 역할 |
|---|---|
| Host | 사용자가 실제로 상호작용하는 app/CLI/IDE agent. 여러 MCP client를 만들고 lifecycle, permissions, user consent를 조정 |
| MCP Client | host 내부에서 특정 server와 1:1 stateful session을 유지하는 protocol-level connector |
| MCP Server | tools/resources/prompts를 노출하고, negotiated capability가 있으면 roots/sampling/elicitation 요청도 보낼 수 있는 provider |
| External System | DB, 문서, 파일, SaaS, 사내 API 등 |

### 반드시 강조할 포인트

> 모델이 MCP 패킷을 직접 보내는 것이 아니다.  
> host/runtime의 MCP client가 model의 tool use 의도를 MCP 요청으로 바꾼다.

또한 MCP client는 단순 HTTP wrapper가 아니다.  
protocol negotiation, capability exchange, subscriptions, notifications, security boundary를 관리하는 host 내부 component다.

---

## 6. MCP capability는 server와 client를 나눠야 한다

이번 챕터에서 가장 중요한 보강 포인트다.

MCP를 "server가 tools/resources/prompts를 제공하는 프로토콜" 로만 설명하면 반쪽짜리다. 공식 lifecycle 문서의 initialize 예시는 client가 `roots`, `sampling`, `elicitation` capabilities를 보내고, server가 `logging`, `prompts`, `resources`, `tools` capabilities를 응답하는 구조를 보여준다.

따라서 수업에서는 server features와 client features를 처음부터 나눠서 설명해야 한다.

| 방향 | Capability | 의미 |
|---|---|---|
| Client | `roots` | client가 server에게 관련 filesystem root 목록을 제공 |
| Client | `sampling` | server가 client에게 LLM generation을 요청 |
| Client | `elicitation` | server가 client를 통해 사용자 입력을 요청 |
| Client | `experimental` | 비표준/실험적 client feature |
| Server | `tools` | server가 호출 가능한 tool을 노출 |
| Server | `resources` | server가 읽을 수 있는 resource를 노출 |
| Server | `prompts` | server가 prompt template을 노출 |
| Server | `logging` | server가 structured log message를 보냄 |
| Server | `completions` | server가 argument autocompletion을 지원 |
| Server | `experimental` | 비표준/실험적 server feature |

---

## 7. Server Features: tools / resources / prompts

이번 주 과제에서 직접 만들 server capability는 우선 이 세 가지다.

## 7-1. Tools

- model이 호출할 수 있는 실행 기능
- 예: API 호출, 계산, 파일 작업, 배포 명령, 문서 조회 후 가공
- user interaction model로는 model-controlled에 가깝다

## 7-2. Resources

- host 또는 모델이 읽을 수 있는 structured context/data
- 예: 문서, 설정 파일, schema, 보고서, 로그, 저장된 노트
- user interaction model로는 application-driven에 가깝다
- resource subscription이 있으면 resource 변경 notification과 연결된다

## 7-3. Prompts

- 인자를 받아 prompt template이나 workflow scaffold를 반환하는 capability
- 예: "코드 리뷰 prompt", "incident triage prompt", "DB migration checklist prompt"
- user interaction model로는 user-controlled에 가깝다

## 7-4. Logging / completions

- `logging`은 server가 structured log notification을 client에게 보낼 수 있게 한다
- `completions`는 prompt/resource argument 자동완성 같은 보조 기능에 쓰인다
- 초반 과제 범위는 아니지만 capability negotiation 표에는 포함한다

---

## 8. Client Features: roots / sampling / elicitation

이 챕터에서 빠지면 안 되는 부분이다.

## 8-1. Roots

`roots`는 client가 server에게 관련 filesystem root를 알려주는 기능이다.

- host/coding agent가 workspace/project root를 알고 있다
- client는 server가 참고해야 할 root URI 목록을 제공한다
- roots list가 바뀌면 `notifications/roots/list_changed`를 보낼 수 있다
- roots는 scope hint이며, 완전한 access-control enforcement 자체는 아니다

coding agent 관점에서는 workspace picker, repository boundary, sandbox scope와 함께 설명하면 좋다.

## 8-2. Sampling

`sampling`은 server가 client에게 LLM generation을 요청할 수 있게 하는 기능이다.

- server가 직접 model API key를 갖지 않아도 된다
- model access와 model selection은 client/host가 통제한다
- server는 `sampling/createMessage`를 요청한다
- 공식 spec은 sampling request에 대해 human-in-the-loop을 두고 사용자가 거절할 수 있게 하라고 권장한다

수업에서 강조할 한 문장:

> Sampling은 MCP server가 "나도 LLM reasoning이 필요하다"고 client에게 요청하는 구조다.  
> 이때 model access, permission, user review는 client/host 쪽에 남는다.

## 8-3. Elicitation

`elicitation`은 server가 client를 통해 사용자에게 추가 정보를 요청하는 기능이다.

- server가 작업 중 사용자 입력이 더 필요하다
- client는 어떤 server가 왜 요청하는지 사용자에게 보여준다
- 사용자는 `accept`, `decline`, `cancel` 중 하나로 응답한다
- structured schema 기반 form UI로 표현할 수 있다

approval과 elicitation은 비슷하지만 다르다.

| 항목 | Approval | Elicitation |
|---|---|---|
| 목적 | 실행 허가 | 추가 정보 수집 |
| 대표 질문 | 이 행동을 해도 되나? | 이 정보를 제공할 것인가? |
| 응답 | allow / deny | accept / decline / cancel |
| 데이터 | decision 중심 | structured input 가능 |

---

## 9. Notifications는 별도 protocol utility로 설명한다

notification은 capability 하나라기보다 JSON-RPC 기반 one-way message다.

| Notification | 방향 | 의미 |
|---|---|---|
| `notifications/initialized` | client -> server | initialization 완료 |
| `notifications/roots/list_changed` | client -> server | client roots 목록 변경 |
| `notifications/tools/list_changed` | server -> client | tool 목록 변경 |
| `notifications/resources/list_changed` | server -> client | resource 목록 변경 |
| `notifications/resources/updated` | server -> client | subscribed resource 변경 |
| `notifications/prompts/list_changed` | server -> client | prompt 목록 변경 |
| `notifications/progress` | 양방향 가능 | long-running request 진행 상황 |
| `notifications/cancelled` | 양방향 가능 | in-flight request 취소 |
| `notifications/message` | server -> client | structured logging message |

progress와 cancellation은 chapter 2.2의 human-in-the-loop 설명과 직접 연결된다.

---

## 10. capability를 주도권 기준으로 설명하기

이 구분은 수업에서 잘 먹힌다.

| capability | 기본 interaction 감각 |
|---|---|
| Tools | model-controlled |
| Resources | application-driven |
| Prompts | user-controlled |
| Roots | client/workspace-controlled |
| Sampling | server-requested, client-approved |
| Elicitation | server-requested, user-answered |

이렇게 설명하면 server feature와 client feature가 섞이지 않는다.

---

## 11. MCP lifecycle

MCP는 단순한 function call format이 아니라 lifecycle을 가진다.

수업에서는 아래 흐름으로 설명하면 충분하다.

1. host가 server connection 정보를 읽는다
2. client가 transport를 연다
3. client가 `roots` / `sampling` / `elicitation` 같은 client capabilities를 포함해 initialize를 보낸다
4. server가 `tools` / `resources` / `prompts` / `logging` 같은 server capabilities를 응답한다
5. server가 제공하는 tools/resources/prompts 목록을 조회한다
6. host가 이를 자기 runtime surface에 등록한다
7. 필요할 때 tools call / resources read / prompts get을 수행한다
8. operation 중 server가 roots/list, sampling/createMessage, elicitation/create 같은 server-to-client request를 보낼 수 있다
9. 세션 종료 또는 host shutdown 시 transport와 관련 리소스를 정리한다

```mermaid
sequenceDiagram
    participant Host
    participant Client as MCP Client
    participant Server as MCP Server

    Host->>Client: configure server
    Client->>Server: initialize(client capabilities)
    Server-->>Client: server capabilities
    Client->>Server: initialized
    Client->>Server: tools/list, resources/list, prompts/list
    Server-->>Client: advertised server features
    Client->>Server: tools/call or resources/read
    opt server-to-client request
        Server->>Client: roots/list or sampling/createMessage or elicitation/create
        Client-->>Server: roots / LLM result / user response
    end
    Server-->>Client: result
    Client->>Host: normalized result
```

---

## 12. lifecycle을 더 세밀하게 풀면

## 12-1. Initialization

- client가 server와 handshake를 시작한다
- protocol version / supported capability / instruction 같은 메타정보가 오갈 수 있다

### 수업 포인트

이 단계는 "연결 됨/안 됨" 이상의 의미가 있다.  
host는 이때 server가 무엇을 제공하는지 이해한다.

## 12-2. Discovery

- `tools/list`
- `resources/list`
- `prompts/list`

### 수업 포인트

발견된 capability는 host 내부 registry로 옮겨간다.  
모델은 raw MCP server가 아니라 host가 재구성한 surface를 보게 된다.

## 12-3. Invocation / Retrieval

- `tools/call`
- `resources/read`
- `prompts/get`

### 수업 포인트

tool만 실행되는 것이 아니라, resource read나 prompt fetch도 distinct interaction이라는 점을 꼭 분리한다.

## 12-4. Shutdown / Cleanup

- stdio subprocess 종료
- network connection 정리
- idle session cleanup

### 수업 포인트

MCP integration은 declaration이 아니라 lifecycle management 문제이기도 하다.

---

## 13. transport를 어떻게 설명할 것인가

이번 주 준비 기준으로는 아래 정도로 설명하면 충분하다.

- stdio 기반 연결
- HTTP 계열 연결
- product/framework에 따라 transport object lifecycle이 다름

### 수업에서 솔직하게 말해 두면 좋은 점

- transport naming과 권장 방식은 공식 문서 업데이트에 따라 바뀔 수 있다
- 따라서 발표 직전에는 공식 문서 기준으로 transport terminology를 한 번 더 재검증하는 것이 좋다
- 하지만 개념적으로 중요한 것은 "subprocess로 붙이느냐 / remote endpoint로 붙이느냐" 이다

즉 이번 챕터의 본질은 protocol capability이지 transport taxonomy 그 자체가 아니다.

---

## 14. MCP는 결국 어디에 붙는가

중요한 mental model:

```text
MCP server
-> host의 MCP client layer가 연결
-> discovered tools/resources/prompts를 host registry로 흡수
-> model은 host가 조합한 surface만 본다
```

따라서 MCP는 모델과 직접 맞닿아 있기보다 host/runtime 레이어에 붙는다고 이해하는 것이 정확하다.

---

## 15. 보안과 신뢰 경계

MCP는 기능 확장의 표준이지만, 그만큼 신뢰 경계도 중요하다.

반드시 짚어야 하는 질문:

1. 이 server를 누가 운영하는가?
2. 어떤 tool이 side effect를 낼 수 있는가?
3. resource read 범위는 어디까지인가?
4. user approval을 어디서 걸 것인가?
5. secrets는 host가 주입하는가, server가 직접 관리하는가?

이 질문이 product chapter에서 permissions/sandbox와 바로 연결된다.

---

## 16. local tool과 MCP tool의 차이

| 항목 | Local Tool | MCP Tool |
|---|---|---|
| 정의 위치 | host 코드 안 | 외부 server |
| 실행 경로 | host가 직접 함수 호출 | host -> client -> server |
| discovery 필요 여부 | 보통 불필요 | 필요 |
| lifecycle | host process 수명과 일치 | transport/session 관리 필요 |
| 재사용성 | host 내부 재사용 위주 | 여러 host/product 간 재사용에 유리 |

이 차이를 분리해 두면 chapter 4 이해가 쉬워진다.

---

## 17. 디버깅 관점에서 보는 MCP

MCP를 디버깅할 때는 "모델" 보다 "연결 계층" 을 먼저 봐야 한다.

### 추천 디버깅 순서

1. server 단독으로 띄울 수 있는가
2. initialize가 성공하는가
3. list tools/resources/prompts가 정상인가
4. tool/resource 하나를 수동 호출했을 때 응답이 정상인가
5. host가 discovery한 결과를 registry에 넣는가
6. 모델이 실제로 그 capability를 선택하는가

### 왜 중요한가

tool selection 실패와 MCP transport 실패를 구분하지 못하면 문제를 잘못 진단하게 된다.

---

## 18. 이번 주 과제와의 연결

이번 주 과제에서 "resource 2개 + tool 2개를 포함한 stdio MCP server" 를 만들게 한 이유는 분명하다.

- tool만 만들면 MCP를 tool-calling wrapper로 오해하기 쉽다
- resource까지 만들어 봐야 MCP가 더 넓은 capability layer라는 점이 몸에 들어온다
- stdio transport를 직접 연결해 봐야 lifecycle, config, attachment 감각이 생긴다

즉 assignment는 chapter 3의 개념을 직접 손으로 구현하게 하는 장치다.

---

## 19. 로컬 코드/문서와 연결되는 포인트

chapter 3은 특정 하나의 framework 코드보다 "공통 protocol 관점" 이 중심이지만, 아래 로컬 자료와 연결해서 설명하면 좋다.

- Gemini CLI의 MCP 문서:
  - `week5/reference/agents/gemini-cli/docs/tools/mcp-server.md`
  - discovery layer, execution layer, resources registration 설명이 비교적 선명하다
- OpenHands가 자체 MCP server를 노출하는 예:
  - `week5/reference/agents/openhands/openhands/server/routes/mcp.py`
- OpenClaw의 channel/tool bridging 예:
  - `week5/reference/agents/openclaw/src/mcp/channel-bridge.ts`
  - `week5/reference/agents/openclaw/src/mcp/channel-server.ts`
  - `week5/reference/agents/openclaw/src/mcp/channel-tools.ts`

즉 chapter 3은 protocol 정의 자체를 다루지만, chapter 4로 넘어가기 전에 이미 여러 product가 MCP를 단지 "호출 대상" 이 아니라 runtime subsystem으로 보고 있음을 암시해 준다.

공식 문서는 아래 순서로 확인하면 된다.

- MCP Architecture: https://modelcontextprotocol.io/specification/2025-06-18/architecture/index
- MCP Lifecycle: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
- MCP Roots: https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- MCP Sampling: https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- MCP Elicitation: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- MCP Schema / Notifications: https://modelcontextprotocol.io/specification/2025-06-18/schema

---

## 20. 학생들이 반드시 답할 수 있어야 하는 질문

1. tool calling과 MCP의 차이는 무엇인가?
2. MCP에서 host, client, server는 각각 어디에 위치하는가?
3. server features와 client features는 어떻게 다른가?
4. tools/resources/prompts는 각각 어떤 성격인가?
5. roots/sampling/elicitation은 각각 어떤 client control을 제공하는가?
6. MCP server를 붙였을 때 model이 직접 보는 것은 무엇인가?
7. stdio/remote transport 차이는 개념적으로 무엇인가?
8. 왜 MCP는 trust boundary와 approval 문제를 피할 수 없는가?

---

## 21. 이 챕터의 결론

1. MCP는 tool calling의 대체재가 아니라 상위 통합 레이어다.
2. server features는 tools/resources/prompts이고, client features는 roots/sampling/elicitation이다.
3. 모델은 MCP를 직접 다루지 않고, host runtime의 client layer가 protocol interaction을 담당한다.
4. sampling, elicitation, notifications는 human-in-the-loop과 직접 연결된다.
5. 따라서 MCP를 이해한다는 것은 곧 integration layer와 lifecycle을 이해한다는 뜻이다.

---

## 22. 다음 챕터로 넘어가는 연결 문장

이제 마지막 질문이 남는다.

> 그러면 이 MCP는 실제 framework나 coding agent product 안에서  
> 어디에 등록되고, 어떤 config를 거쳐서, 어떤 registry로 들어가며,  
> built-in tool과는 어떻게 합쳐지는가?

그 답이 chapter 4다.
