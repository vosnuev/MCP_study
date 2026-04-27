# Week 5 - Chapter 3
## MCP는 무엇이고, 어떤 기능과 구조를 가지는가

이 챕터는 **MCP 자체를 정면으로 다루는 블록**이다.

목표는 단순히 “MCP 서버를 agent에 붙이는 법”이 아니라,

- MCP가 정확히 무엇인지
- tool calling과 무엇이 다른지
- server / client / host가 어디에 위치하는지
- 어떤 capability를 제공하는지
- 어떤 lifecycle로 동작하는지
- 어떻게 디버깅하는지

를 분명하게 잡는 것이다.

---

## 0. 시작 질문
이 챕터는 아래 질문으로 시작하면 좋다.

> **“tool calling이랑 MCP가 뭐가 다른데요?”**

이 질문에 대한 이번 수업용 답은 다음과 같이 정리할 수 있다.

### 짧은 답
- **tool calling**은 모델이 어떤 tool을 써야 한다고 표현하고, runtime이 그것을 실행하는 **행동 메커니즘**이다.
- **MCP**는 tools / resources / prompts를 client-server 형태로 표준화해 노출하는 **통합 프로토콜 레이어**다.

### 더 정확한 답
- tool calling은 MCP 없이도 가능하다.  
  예: 로컬 Python function tool
- MCP는 tool calling만 포함하는 게 아니다.  
  resources, prompts, lifecycle, capability negotiation, transport, authorization까지 다룬다.
- 즉 **MCP는 tool calling보다 넓은 통합 규약**이라고 보면 된다.

---

## 1. Tool Calling vs MCP 비교표

| 항목 | Tool Calling | MCP |
|---|---|---|
| 정체 | 실행 요청 메커니즘 | 통합 프로토콜 |
| 핵심 목적 | 모델이 실행 의도를 표현하게 하기 | 외부 tools/resources/prompts를 표준 연결 방식으로 제공 |
| 최소 구성 | model output + parser + executor | host + MCP client + MCP server + transport |
| 로컬 함수만으로 가능? | 가능 | 보통 불필요 |
| tools 외 다른 것 포함? | 보통 아님 | 포함 (resources, prompts, client features) |
| capability negotiation 포함? | 보통 아님 | 포함 |
| authorization framework 포함? | 보통 아님 | HTTP transport 기준 포함 |
| 대표 질문 | “모델이 어떻게 tool을 호출하게 되지?” | “서버를 어떻게 연결하고 어떤 기능을 노출하지?” |

---

## 2. MCP의 actor map
MCP는 최소한 아래 actor를 분리해서 봐야 한다.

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
| Host | 실제 사용자가 쓰는 app 또는 coding agent. 여러 MCP client instance를 만들고 lifecycle/permission/user consent를 관리 |
| MCP Client | host 내부에서 특정 MCP server와 1:1 stateful session을 유지하는 protocol-level connector |
| MCP Server | tools / resources / prompts를 제공하고, negotiated client capability가 있으면 roots/sampling/elicitation 요청도 보낼 수 있는 server |
| External System | API, 파일시스템, DB, SaaS, 문서 저장소 등 |

### 이 챕터에서 꼭 강조할 것
> **모델이 MCP packet을 직접 보내는 것이 아니라, host/runtime의 MCP client가 모델의 tool use 의도를 MCP 요청으로 변환한다.**

또 하나 중요한 점:

> MCP client는 그냥 HTTP client wrapper가 아니다.  
> protocol negotiation, capability exchange, subscriptions, notifications, security boundary를 관리하는 host 내부 component다.

---

## 3. MCP capability는 Server Feature와 Client Feature를 나눠야 한다
기존 초안은 server feature인 **tools / resources / prompts** 중심으로만 설명했다.  
하지만 MCP specification은 client도 capability를 선언한다.

공식 lifecycle 문서 기준으로 initialization에서 client는 `roots`, `sampling`, `elicitation` 같은 client capabilities를 보내고, server는 `tools`, `resources`, `prompts`, `logging`, `completions` 같은 server capabilities를 응답한다.

### 3-1. Capability split

| 방향 | Capability | 의미 |
|---|---|---|
| Client | `roots` | client가 server에게 관련 filesystem root 목록을 제공할 수 있음 |
| Client | `sampling` | server가 client에게 LLM generation을 요청할 수 있음 |
| Client | `elicitation` | server가 client를 통해 사용자에게 추가 정보를 요청할 수 있음 |
| Client | `experimental` | 비표준/실험적 client feature |
| Server | `tools` | server가 호출 가능한 tool을 노출함 |
| Server | `resources` | server가 읽을 수 있는 resource를 노출함 |
| Server | `prompts` | server가 prompt template을 노출함 |
| Server | `logging` | server가 structured log message를 보낼 수 있음 |
| Server | `completions` | server가 argument autocompletion을 지원함 |
| Server | `experimental` | 비표준/실험적 server feature |

수업에서 반드시 말할 것:

> MCP는 "server가 tools/resources/prompts를 제공한다"에서 끝나지 않는다.  
> client도 roots/sampling/elicitation 같은 capability를 제공하고, 이 capability가 human-in-the-loop과 host control을 가능하게 만든다.

---

## 4. Server Features: tools / resources / prompts
이번 주 과제에서 직접 만들 server capability는 우선 server feature 3종이다.

### 4-1. Tools
- 모델이 호출할 수 있는 실행 기능
- 예: DB 질의, API 호출, 계산, 파일 작업
- user interaction model로는 model-controlled에 가깝다

### 4-2. Resources
- 모델이나 host에게 제공할 수 있는 context/data
- 예: 파일, schema, 보고서, 문서, app-specific data
- user interaction model로는 application-driven에 가깝다
- `resources/subscribe`와 `notifications/resources/updated`를 통해 변경 알림을 받을 수 있다

### 4-3. Prompts
- structured prompt template / workflow template
- arguments를 받아 custom prompt를 반환할 수 있음
- user interaction model로는 user-controlled에 가깝다

### 4-4. Logging / completions
- `logging`은 server가 structured log notification을 보낼 수 있게 한다
- `completions`는 prompt/resource argument 자동완성 같은 보조 기능에 쓰인다
- 초반 과제 범위는 아니지만 capability negotiation 표에는 포함해야 한다

---

## 5. Client Features: roots / sampling / elicitation
이번 보강에서 가장 중요한 부분이다.

### 5-1. Roots
`roots`는 client가 server에게 관련 filesystem root를 알려주는 기능이다.

수업에서 설명할 방식:

- host/coding agent가 workspace/project root를 알고 있다
- client는 server가 이해해야 할 root URI 목록을 제공할 수 있다
- roots list가 바뀌면 `notifications/roots/list_changed`를 보낼 수 있다
- roots는 중요한 scope hint지만, 그 자체만으로 완전한 access-control enforcement는 아니다

coding agent와의 연결:

- workspace picker
- repository boundary
- sandbox scope
- file search 대상 제한

### 5-2. Sampling
`sampling`은 server가 client에게 LLM generation을 요청할 수 있게 하는 기능이다.

이게 중요한 이유:

- server가 직접 model API key를 갖지 않아도 된다
- model access와 model selection은 client/host가 통제한다
- server는 `sampling/createMessage`로 generation을 요청한다
- official spec은 sampling request에 대해 human-in-the-loop을 두고 사용자가 거절할 수 있게 하라고 권장한다

수업용 한 문장:

> Sampling은 MCP server가 "나도 LLM reasoning이 필요하다"고 client에게 요청하는 구조다.  
> 이때 model access, permission, user review는 client/host 쪽에 남는다.

### 5-3. Elicitation
`elicitation`은 server가 client를 통해 사용자에게 추가 정보를 요청하는 기능이다.

수업에서 설명할 방식:

- server가 작업 중 사용자 입력이 더 필요하다
- client가 어떤 server가 왜 요청하는지 보여준다
- 사용자는 accept / decline / cancel을 선택한다
- structured schema 기반 form UI로 표현할 수 있다

approval과의 차이:

| 구분 | Approval | Elicitation |
|---|---|---|
| 질문 | 이 행동을 실행해도 되는가? | 추가 정보를 제공할 것인가? |
| 응답 | allow / deny | accept / decline / cancel |
| 데이터 | 실행 허가 중심 | structured user input 가능 |
| 위치 | tool execution gate | MCP server-to-client nested request |

### 5-4. Client features와 human-in-the-loop
roots, sampling, elicitation은 모두 client/host가 사용자 통제권을 유지해야 의미가 있다.

- roots: 어떤 workspace를 server에게 보여줄지 사용자가 통제
- sampling: server가 요청한 LLM call을 사용자가 검토/거부 가능
- elicitation: server가 요청한 사용자 입력을 사용자가 검토/제공/거부 가능

따라서 chapter 3의 client capabilities는 chapter 2.2의 HITL/approval 파트와 직접 연결된다.

---

## 6. Notifications는 capability라기보다 protocol utility다
사용자가 언급한 notification도 별도로 분리해서 설명해야 한다.

MCP에서 notification은 JSON-RPC 기반 one-way message다.  
특정 capability에 붙어 있는 notification도 있고, cross-cutting utility로 쓰이는 notification도 있다.

### 6-1. 수업에서 짚을 notification 예시

| Notification | 방향 | 의미 |
|---|---|---|
| `notifications/initialized` | client -> server | initialization 완료 후 operation phase 진입 |
| `notifications/roots/list_changed` | client -> server | client roots 목록 변경 |
| `notifications/tools/list_changed` | server -> client | server tool 목록 변경 |
| `notifications/resources/list_changed` | server -> client | server resource 목록 변경 |
| `notifications/resources/updated` | server -> client | subscribed resource 변경 |
| `notifications/prompts/list_changed` | server -> client | prompt 목록 변경 |
| `notifications/progress` | 양방향 가능 | long-running request 진행 상황 |
| `notifications/cancelled` | 양방향 가능 | in-flight request 취소 |
| `notifications/message` | server -> client | structured logging message |

### 6-2. HITL과의 연결
progress와 cancellation은 특히 human-in-the-loop 설명에 중요하다.

- 사용자는 long-running request가 어디까지 진행됐는지 볼 수 있어야 한다
- 사용자는 중간에 취소할 수 있어야 한다
- host는 cancellation/progress를 UI에 반영할 수 있어야 한다

즉 notification은 "agent가 지금 무엇을 하고 있는지"를 사람이 이해하고 개입할 수 있게 만드는 기반이다.

---

## 7. capability를 “누가 주도하느냐” 기준으로 설명하면 좋다
MCP 문서의 user interaction model 차이를 수업에서 짚어주면 인상 깊다.

| capability | 기본 interaction 감각 |
|---|---|
| Tools | **model-controlled** |
| Resources | **application-driven** |
| Prompts | **user-controlled** |
| Roots | **client/workspace-controlled** |
| Sampling | **server-requested, client-approved** |
| Elicitation | **server-requested, user-answered** |

이렇게 설명하면 server feature와 client feature가 분리된다.

---

## 8. MCP Lifecycle
이 챕터에서 반드시 넣어야 하는 그림.

```mermaid
sequenceDiagram
    participant Host
    participant Client as MCP Client
    participant Server as MCP Server

    Host->>Client: 서버 연결 준비
    Client->>Server: initialize(client capabilities: roots/sampling/elicitation)
    Server-->>Client: server info + server capabilities
    Client->>Server: initialized / operation phase
    Client->>Server: tools/list or resources/list or prompts/list
    Server-->>Client: available features
    Client->>Server: tools/call / resources/read / prompts/get
    opt server-to-client request during operation
        Server->>Client: roots/list or sampling/createMessage or elicitation/create
        Client-->>Server: roots / LLM result / user response
    end
    Server-->>Client: structured result
    Client->>Host: result 전달
```

### lifecycle 단계
1. **Initialization**
   - protocol version negotiation
   - capability negotiation
   - implementation info 교환

2. **Operation**
   - tools/list
   - tools/call
   - resources/list/read
   - prompts/list/get
   - logging / progress / notifications

3. **Shutdown**
   - 연결 종료
   - subprocess cleanup / connection cleanup

### 수업에서 꼭 말할 것
- initialization은 반드시 먼저 와야 함
- capability를 협상하고 나서 operation phase로 들어감
- client capability와 server capability가 서로 다르다는 점을 initialize 예시에서 보여줄 것
- 따라서 “MCP 서버를 붙인다”는 건 단순 config 추가가 아니라 handshake가 일어난다는 뜻임

---

## 9. Transport와 Authorization
이번 주는 구현보다 구조 이해가 목적이므로, transport/auth는 아래 정도로 잡으면 충분하다.

### 9-1. STDIO
- local subprocess를 띄워 stdin/stdout으로 통신
- editor/CLI/coding agent에 붙이기 쉬움
- 이번 주 실습 기본 경로로 적합

### 9-2. Streamable HTTP
- remote MCP server에 붙을 때 유용
- HTTP 기반 authorization 흐름과 연결되기 쉬움

### 9-3. SSE
- 과거 문서/예시에서 많이 보임
- 일부 클라이언트/문서에 남아 있지만, 최신 문서에서는 streamable HTTP 우선 경향을 함께 언급하는 편이 좋다

### 9-4. Authorization
- HTTP transport에서는 authorization spec이 중요
- STDIO transport에서는 보통 환경변수/로컬 credential 기반
- 즉 이번 주 기본 과제는 **stdio 로컬 MCP server** 로 두고,
  remote HTTP + OAuth는 branch/bonus로 빼는 게 자연스럽다

---

## 10. 디버깅과 테스트 도구
이 챕터는 “스펙 설명”만 하면 추상적이기 때문에,
도구까지 같이 보여줘야 한다.

### 10-1. MCP Inspector
가장 정석적인 디버깅 도구.
- `npx @modelcontextprotocol/inspector ...`
- npm / PyPI / 로컬 서버 모두 검사 가능
- stdio 기반 로컬 서버 테스트에 특히 좋음

### 10-2. Postman
MCP server를 테스트하고 평가하는 도구 체인으로 보여주기 좋다.
- MCP requests 생성
- MCP server 생성
- local STDIO server / remote streamable HTTP server 테스트
- authentication 흐름 실험

### 10-3. Example Servers / Reference Servers
초반에 capability를 다 보여주기 좋은 예시.
- everything
- filesystem
- git
- memory
- sequential thinking
- time

---

## 11. 이번 챕터에서 바로 보여주면 좋은 practical flow
1. MCP란 무엇인가  
2. tool calling과 무엇이 다른가  
3. actor map: host / client / server  
4. capability 3종: tools / resources / prompts  
5. lifecycle: initialize → operation → shutdown  
6. transport: stdio vs remote HTTP  
7. 실습 예고: Python SDK + uv로 stdio server 만들기  
8. Inspector / Postman으로 디버깅하기  

이 흐름이면 챕터 4에서 실제 agent/product 연결로 넘어가기가 좋다.

---

## 12. 수업에서 써먹기 좋은 opening 문장
다음 식으로 시작하면 좋다.

> “tool calling은 모델이 실행 의도를 표현하는 메커니즘이고,  
> MCP는 그 실행 기능과 context를 여러 클라이언트에서 공통으로 연결하기 위한 프로토콜입니다.  
> 즉 MCP는 function calling의 대체재라기보다, 그 위에 더 많은 capability와 재사용성을 얹은 표준화 계층입니다.”

---

## 13. 이번 챕터에서 branch로 빼는 것
이번 주차에서는 너무 깊게 들어가지 않는 게 좋은 내용들.

- authorization 세부 RFC 레벨
- roots / sampling / elicitation의 SDK별 구현 차이
- remote deployment production pattern
- enterprise trust boundary 설계
- connector marketplace 정책

이건 spec 읽기 세션이나 bonus 자료로 빼는 편이 낫다.

---

## 14. 이 챕터에서 참고할 영상 레퍼런스
사용자가 준 링크는 챕터 3 도입용 보조자료로 쓰기 좋다.

### 영상 1
- 제목: **Model Context Protocol (MCP) Explained: The New Standard ...**
- 링크: https://www.youtube.com/watch?v=rmphqjsc4Po
- 활용 포인트:
  - “tool calling vs MCP 차이” 도입
  - function call을 넘어서 protocol layer가 왜 필요한지 소개

### 영상 2
- 제목: **Understanding Model Context Protocol (MCP)**
- 링크: https://www.youtube.com/watch?v=f2Si9ykUiZ4
- 활용 포인트:
  - MCP 전체 그림을 입문용으로 깔기
  - spec 읽기 전에 한 번 감각 잡기

> 수업에서는 이 영상을 본문 대신 쓰기보다는,
> “도입/복습용 보조자료”로 두는 게 좋다.  
> 메인은 어디까지나 공식 문서와 직접 실습이다.

---

## 15. 이 챕터가 끝나면 가져가야 하는 것
- MCP는 tool calling 그 자체가 아니라 더 넓은 protocol layer다
- MCP server는 tools / resources / prompts를 노출할 수 있다
- MCP client도 roots / sampling / elicitation capability를 선언할 수 있다
- host / client / server를 구분해야 구조가 보인다
- initialize / capability negotiation / operation lifecycle을 이해해야 한다
- sampling / elicitation / notifications는 human-in-the-loop 설명과 직접 연결된다
- 실습은 stdio 기반으로 시작하고, Inspector/Postman으로 디버깅할 수 있다

---

## 16. 참고 레퍼런스
### 공식 문서
- MCP Specification
- MCP Architecture Overview
- MCP Lifecycle
- MCP Tools / Resources / Prompts
- MCP Roots / Sampling / Elicitation
- MCP Notifications / Schema
- MCP Authorization
- MCP SDKs
- MCP Inspector
- Example Servers
- Postman MCP Server / MCP Requests

### 보조 영상
- Model Context Protocol (MCP) Explained: The New Standard ...
- Understanding Model Context Protocol (MCP)

## 17. 공식 문서 URL
### MCP Spec / Docs
- https://modelcontextprotocol.io/specification/2025-06-18
- https://modelcontextprotocol.io/specification/2025-06-18/basic
- https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
- https://modelcontextprotocol.io/specification/2025-06-18/architecture/index
- https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- https://modelcontextprotocol.io/specification/2025-06-18/server/prompts
- https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- https://modelcontextprotocol.io/specification/2025-06-18/schema
- https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- https://modelcontextprotocol.io/docs/learn/architecture
- https://modelcontextprotocol.io/docs/tools/inspector
- https://modelcontextprotocol.io/examples

### Postman
- https://learning.postman.com/docs/postman-ai/mcp-requests/overview
- https://learning.postman.com/docs/postman-ai/mcp-servers/overview
- https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/overview
- https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/postman-mcp-local-server
- https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/postman-mcp-remote-server

### OpenAI / OpenAI SDK references
- https://developers.openai.com/api/docs/guides/tools-connectors-mcp
- https://openai.github.io/openai-agents-python/mcp/

### 보조 영상
- https://www.youtube.com/watch?v=rmphqjsc4Po
- https://www.youtube.com/watch?v=f2Si9ykUiZ4
