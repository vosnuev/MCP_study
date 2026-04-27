# Week 5 - Chapter 2.2
## Human-in-the-loop / Approval / Permission Gate는 어디에 들어가는가

이 문서는 Chapter 2의 보강 문서다.

Chapter 2가 tool calling runtime loop의 공통 구조를 설명했다면, 이 문서는 그 loop 안에서 **human-in-the-loop, approval, permission, policy gate**가 어디에 들어가는지를 별도로 다룬다.

---

## 0. 이 파트를 따로 빼는 이유

tool calling을 설명할 때 approval을 한 줄로만 넘기면 실제 coding agent UX를 설명할 수 없다.

예를 들어 coding agent에서 아래 상황은 모두 같은 "tool execution 전후 제어" 문제다.

- shell command 실행 전에 사용자 승인 받기
- 파일 수정 전에 diff 보여주고 승인 받기
- MCP server가 sampling을 요청했을 때 사용자가 거절할 수 있게 하기
- MCP server가 추가 정보를 요청했을 때 사용자가 accept / decline / cancel 할 수 있게 하기
- 위험한 tool은 자동 실행하지 않고 per-tool policy를 적용하기

즉 human-in-the-loop은 UI 기능이 아니라 runtime loop를 분기시키는 제어 지점이다.

---

## 1. Chapter 2 loop 안에서의 위치

기존 loop는 아래와 같다.

```text
model call
-> tool invocation output
-> parsing
-> validation / approval
-> dispatch
-> execution
-> result injection
-> next model step
```

human-in-the-loop은 주로 `validation / approval` 단계에 들어가지만, 실제로는 세 군데에 걸친다.

| 위치 | 역할 |
|---|---|
| Before execution | 실행 전에 승인/거부/수정 여부를 결정 |
| During execution | long-running 작업의 progress/cancel/interrupt 처리 |
| After execution | tool result 또는 generated result를 사용자에게 보여주고 다음 단계 승인 |

따라서 approval은 단순한 yes/no modal이 아니라, runtime state transition이다.

---

## 2. 가장 기본적인 approval state machine

```mermaid
stateDiagram-v2
    [*] --> ModelStep
    ModelStep --> ToolCallParsed
    ToolCallParsed --> PolicyCheck
    PolicyCheck --> Execute: auto-allow
    PolicyCheck --> AskUser: requires approval
    PolicyCheck --> Blocked: deny policy
    AskUser --> Execute: approve
    AskUser --> Blocked: deny
    AskUser --> Modified: edit args / scope
    Modified --> Execute
    Execute --> InjectResult
    Blocked --> InjectRejection
    InjectResult --> ModelStep
    InjectRejection --> ModelStep
```

이 그림에서 중요한 점은 `Blocked`도 결과를 model에게 알려야 한다는 것이다.

사용자가 거부했거나 policy가 막았다는 사실을 history/context에 넣어야 model이 다음 행동을 수정할 수 있다.

---

## 3. Approval과 Permission은 다르다

| 개념 | 의미 | 예시 |
|---|---|---|
| Permission | 사전에 정해 둔 허용/거부 규칙 | `Bash(*)` 허용, `rm -rf` 차단 |
| Approval | 실행 시점에 사용자에게 물어보는 상호작용 | 이 command를 실행할까요? |
| Policy | permission과 approval을 결정하는 규칙 체계 | allowlist, denylist, workspace boundary |
| Audit | 실행/거부/승인 내역 기록 | 누가 언제 무엇을 허용했는가 |

수업에서는 이 네 단어를 섞지 않는 것이 중요하다.

---

## 4. Coding agent에서 자주 보이는 approval 패턴

### 4-1. Command approval

- shell command를 실행하기 전에 command string을 보여준다
- 사용자에게 allow / deny / allow for session 같은 선택지를 준다
- 위험 command는 자동 승인 대상에서 제외한다

### 4-2. File edit approval

- 모델이 수정안을 만들고, host가 diff를 보여준다
- 사용자는 accept / reject / edit request를 선택한다
- 적용된 diff는 history와 audit trail에 남는다

### 4-3. MCP tool approval

- custom MCP server의 tool은 built-in tool보다 더 높은 신뢰 검사가 필요할 수 있다
- server 단위 기본 policy와 tool 단위 override를 둘 수 있다
- server 이름, tool 이름, args, source trust를 함께 보여줘야 한다

### 4-4. Session-level trust

- 한 번 승인
- 이번 세션에서만 승인
- 항상 승인
- 항상 거부

이 패턴은 UX처럼 보이지만 실제로는 policy cache와 runtime gate다.

---

## 5. MCP에서 human-in-the-loop이 더 중요해지는 이유

MCP에서는 tool을 host 내부 코드만으로 통제하지 않는다.

외부 server가 아래 행동을 요청할 수 있다.

- tool 실행 결과를 반환한다
- resource를 노출한다
- prompt template을 제공한다
- client에게 LLM sampling을 요청한다
- client에게 사용자 입력을 요청한다

따라서 host/client는 단순 executor가 아니라 사용자 동의와 신뢰 경계를 관리해야 한다.

---

## 6. MCP Sampling과 HITL

공식 MCP spec에서 sampling은 client feature다.

핵심은:

> server가 client에게 LLM generation을 요청할 수 있지만, model access와 permission control은 client 쪽에 남는다.

공식 문서는 sampling에서 human-in-the-loop을 강하게 권장한다.

수업에서 설명할 방식:

1. MCP server가 tool 실행 중 더 많은 reasoning이 필요하다
2. server가 `sampling/createMessage`를 client에게 보낸다
3. client가 사용자에게 요청 내용을 보여준다
4. 사용자는 deny하거나 prompt를 검토/수정할 수 있다
5. client가 자기 LLM provider로 generation을 수행한다
6. 결과가 server로 돌아가고 server는 작업을 계속한다

이 구조가 놀라운 이유는 server가 API key를 직접 갖지 않고도 client를 통해 LLM capability를 사용할 수 있기 때문이다.

---

## 7. MCP Elicitation과 HITL

elicitation도 client feature다.

핵심은:

> server가 interaction 중 추가 사용자 정보를 client에게 요청하고, client가 사용자에게 명확한 UI로 보여준 뒤 accept / decline / cancel 결과를 반환한다.

이것은 coding agent approval과 비슷하지만 목적이 조금 다르다.

| 구분 | Approval | Elicitation |
|---|---|---|
| 질문 | 이 행동을 실행해도 되나? | 추가 정보가 필요한데 제공할 것인가? |
| 응답 | allow / deny | accept / decline / cancel |
| 데이터 | 주로 실행 허가 | structured user input |
| 위치 | tool execution gate | MCP server request 중첩 interaction |

---

## 8. MCP Roots와 user-controlled scope

roots도 client feature다.

client가 server에게 "이번 세션에서 관련 있는 filesystem root는 여기"라고 알려준다.

이것은 엄밀한 access-control enforcement 자체는 아니지만, coding agent 관점에서는 매우 중요한 scope hint다.

수업에서는 이렇게 설명한다.

- workspace/project picker와 연결된다
- server가 어디를 기준으로 검색하거나 작업해야 하는지 알 수 있다
- root list가 바뀌면 `notifications/roots/list_changed`를 보낼 수 있다
- permission/sandbox와 같이 쓰면 사용자에게 더 설명 가능한 scope model을 만들 수 있다

---

## 9. Notification / progress / cancellation도 HITL과 연결된다

MCP notification은 capability 하나라기보다 JSON-RPC 기반 protocol utility다.

중요한 것:

- `notifications/progress`: long-running request 진행 상태를 out-of-band로 전달
- `notifications/cancelled`: 양쪽 모두 in-flight request 취소 의사를 전달 가능
- `notifications/roots/list_changed`: client가 roots 변경을 server에 알림
- `notifications/tools/list_changed`, `notifications/resources/list_changed`, `notifications/prompts/list_changed`: server feature 목록 변경을 client에 알림
- `notifications/resources/updated`: subscribed resource 변경을 client에 알림

이것들은 사용자가 agent 실행을 감시하고 중단하고 다시 판단할 수 있는 UI를 만드는 기반이 된다.

---

## 10. 이 파트에서 가져갈 결론

- HITL은 프롬프트 기법이 아니라 runtime control 문제다.
- tool calling loop에서는 parsing 이후, execution 이전의 policy gate가 핵심이다.
- coding agent product의 approval UX는 이 policy gate를 사용자에게 노출한 것이다.
- MCP에서는 sampling, elicitation, roots, notifications가 client-side human control과 연결된다.
- 따라서 chapter 2에서는 approval gate를 runtime loop의 일부로 설명하고, chapter 3에서는 MCP client capabilities로 다시 설명해야 한다.

---

## 11. 공식 문서 URL

- MCP Lifecycle: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
- MCP Architecture: https://modelcontextprotocol.io/specification/2025-06-18/architecture/index
- MCP Sampling: https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- MCP Elicitation: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- MCP Roots: https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- MCP Schema / Notifications: https://modelcontextprotocol.io/specification/2025-06-18/schema
