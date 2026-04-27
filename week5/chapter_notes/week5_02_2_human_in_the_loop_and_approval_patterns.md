# Week 5 - Chapter 2.2
## Human-in-the-loop / Approval / Permission Gate

## 1. 이 챕터의 역할

이 문서는 Chapter 2의 하위 챕터다.

Chapter 2가 tool calling runtime loop의 공통 구조를 설명했다면, 이 챕터는 그 안에서 human-in-the-loop, approval, permission, policy gate가 어디에 들어가는지를 별도로 정리한다.

핵심은 단순하다.

> human-in-the-loop은 UI 장식이 아니라 tool execution runtime을 분기시키는 control layer다.

---

## 2. 왜 따로 다루어야 하는가

coding agent를 실제로 쓰면 "모델이 tool을 호출했다" 다음에 곧바로 실행되지 않는 경우가 많다.

예를 들어:

- shell command 실행 전에 사용자에게 묻는다
- 파일 변경 diff를 보여주고 승인을 받는다
- 위험한 MCP tool은 매번 approval을 요구한다
- 세션 동안 특정 tool을 allow 또는 deny한다
- long-running 작업을 중간에 cancel한다
- MCP server가 sampling을 요청하면 사용자가 prompt를 보고 거절할 수 있다
- MCP server가 elicitation을 요청하면 사용자가 accept / decline / cancel을 선택한다

이 모든 것은 "사용자에게 물어보는 UI"처럼 보이지만, 실제로는 runtime state machine의 일부다.

---

## 3. Chapter 2 loop에서의 위치

```text
model output
-> parse tool call
-> validate args
-> policy / approval gate
-> dispatch
-> execute
-> inject result
-> next model step
```

approval gate는 `parse` 이후, `dispatch` 이전에 놓인다.

이 위치가 중요하다. tool name과 arguments를 알아야 사용자에게 무엇을 승인할지 보여줄 수 있고, 아직 side effect가 일어나기 전이어야 안전하게 막을 수 있다.

---

## 4. Approval state machine

```mermaid
stateDiagram-v2
    [*] --> ToolCallParsed
    ToolCallParsed --> SchemaValidation
    SchemaValidation --> PolicyGate
    PolicyGate --> Execute: allow
    PolicyGate --> AskUser: prompt
    PolicyGate --> Reject: deny
    AskUser --> Execute: approve
    AskUser --> Reject: deny
    AskUser --> Revise: edit scope or args
    Revise --> Execute
    Execute --> InjectToolResult
    Reject --> InjectRejection
    InjectToolResult --> [*]
    InjectRejection --> [*]
```

`Reject`도 반드시 model에게 알려야 한다.

그렇지 않으면 model은 왜 작업이 진행되지 않았는지 모르고 같은 tool call을 반복할 수 있다.

---

## 5. Approval, permission, policy의 구분

| 개념 | 설명 | 예시 |
|---|---|---|
| Approval | 실행 직전에 사용자에게 묻는 행위 | 이 command를 실행할까요? |
| Permission | 미리 정한 허용/거부 규칙 | `Read`는 허용, `Bash`는 매번 확인 |
| Policy | approval과 permission을 결정하는 전체 규칙 | allowlist, denylist, workspace boundary |
| Sandbox | 실행이 허용된 뒤 side effect 범위를 제한하는 환경 | workspace-write, network disabled |
| Audit | 승인/거부/실행 결과를 기록하는 로그 | 누가 언제 어떤 tool을 승인했는가 |

이 구분을 해두면 Codex, Claude Code, Cline, OpenCode 같은 product의 UX를 훨씬 선명하게 비교할 수 있다.

---

## 6. 일반 tool calling에서의 HITL 패턴

### 6-1. Before execution

- model이 tool call을 낸다
- runtime이 tool name과 arguments를 파싱한다
- policy engine이 자동 실행 가능 여부를 판단한다
- 필요하면 사용자에게 승인 UI를 보여준다

이 단계가 가장 일반적인 approval gate다.

### 6-2. During execution

- long-running command의 progress를 보여준다
- 사용자가 cancel 또는 interrupt할 수 있다
- partial output을 보고 다음 결정을 내릴 수 있다

이 단계는 terminal command, browser automation, data migration, MCP remote call에서 중요하다.

### 6-3. After execution

- tool result를 사용자에게 보여준다
- 모델에게 바로 넘기기 전에 민감 정보를 숨기거나 요약할 수 있다
- 생성 결과를 사용자 검토 후 다음 단계로 넘길 수 있다

이 단계는 sampling result review와도 연결된다.

---

## 7. MCP에서 HITL이 더 강하게 필요한 이유

MCP에서는 capability source가 host 내부 코드만이 아니다.

외부 MCP server가 아래 요청을 할 수 있다.

- tool execution
- resource exposure
- prompt template 제공
- client-side LLM sampling 요청
- client-side user input 요청

따라서 host/client는 "server가 요청했으니 실행"하는 존재가 아니라, 사용자 동의와 보안 경계를 유지하는 조정자다.

---

## 8. MCP Sampling: server가 client에게 LLM 호출을 요청한다

공식 MCP 문서에서 sampling은 client feature다.

의미:

- server가 `sampling/createMessage`로 client에게 LLM generation을 요청할 수 있다
- server는 직접 model API key를 갖지 않아도 된다
- client가 model access, model selection, permission을 통제한다
- spec은 사용자가 sampling request를 거부할 수 있는 human-in-the-loop을 권장한다

수업에서 이 부분은 반드시 강조해야 한다.

> MCP server는 tool만 제공하는 수동 객체가 아니다.  
> negotiated capability가 있으면 server가 client에게 LLM sampling을 요청할 수도 있다.

---

## 9. MCP Elicitation: server가 client를 통해 사용자 입력을 요청한다

elicitation도 client feature다.

의미:

- server가 interaction 중 추가 정보를 요구한다
- client는 어떤 server가 왜 정보를 요청하는지 사용자에게 보여준다
- 사용자는 `accept`, `decline`, `cancel` 중 하나로 응답한다
- structured schema를 통해 form-like UI를 만들 수 있다

approval과 elicitation은 비슷하지만 다르다.

| 항목 | Approval | Elicitation |
|---|---|---|
| 목적 | 실행 허가 | 추가 정보 수집 |
| 대표 질문 | 이 행동을 해도 되나? | 이 정보를 제공할 것인가? |
| 응답 | allow / deny | accept / decline / cancel |
| 데이터 | 보통 decision 중심 | structured input 가능 |

---

## 10. MCP Roots: client가 작업 범위를 알려준다

roots도 client feature다.

의미:

- client가 server에게 관련 filesystem root를 알려준다
- server는 roots를 기준으로 workspace/project context를 이해한다
- roots 변경 시 client가 `notifications/roots/list_changed`를 보낼 수 있다
- roots는 중요한 scope hint지만, 그 자체가 완전한 access-control enforcement는 아니다

coding agent 관점에서는 roots를 sandbox, workspace boundary, file permission과 같이 설명하는 것이 좋다.

---

## 11. Notifications / progress / cancellation

MCP의 notification은 양방향 one-way message다.

HITL 관점에서 중요한 것은 아래다.

- `notifications/progress`: long-running 작업의 진행률/상태를 사용자에게 보여줄 수 있다
- `notifications/cancelled`: 사용자가 취소한 작업을 protocol level에 반영할 수 있다
- `notifications/roots/list_changed`: client-side workspace scope 변경을 server에 알린다
- `notifications/tools/list_changed`: server tool inventory가 바뀌었음을 client가 알 수 있다
- `notifications/resources/updated`: subscribed resource가 바뀌었음을 client가 알 수 있다

이런 notification이 있어야 agent product가 사용자에게 "지금 무엇이 진행 중이고, 무엇을 중단할 수 있는지"를 보여줄 수 있다.

---

## 12. Framework/Product 비교 질문

각 coding agent product를 볼 때 아래 질문을 던지면 된다.

1. tool approval은 tool call parse 이후 어디에서 걸리는가?
2. allow/deny decision은 history에 어떻게 들어가는가?
3. session-level approval cache가 있는가?
4. MCP tool에 built-in tool과 같은 approval policy를 적용하는가?
5. sampling/elicitation 같은 server-to-client request를 지원한다면 사용자에게 어떻게 보여주는가?
6. cancellation/progress notification을 UI에 드러내는가?

---

## 13. 이 챕터의 결론

1. HITL은 tool calling loop의 policy gate다.
2. approval은 UX가 아니라 runtime state transition이다.
3. MCP에서는 client features인 sampling, elicitation, roots가 사용자 통제와 강하게 연결된다.
4. notification/progress/cancellation은 long-running agent workflow를 사람이 이해하고 중단할 수 있게 하는 기반이다.
5. chapter 3의 MCP client capabilities를 이해하려면 이 chapter 2.2를 먼저 보는 편이 좋다.

---

## 14. 공식 문서

- MCP Lifecycle: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
- MCP Architecture: https://modelcontextprotocol.io/specification/2025-06-18/architecture/index
- MCP Sampling: https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- MCP Elicitation: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- MCP Roots: https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- MCP Schema / Notifications: https://modelcontextprotocol.io/specification/2025-06-18/schema
