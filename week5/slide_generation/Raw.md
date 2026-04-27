# Week 5 목차안

> 상태: 구형 초안
> 최신 기준 문서: [week5_tool_using_agents_research_summary.md](./week5_tool_using_agents_research_summary.md)

## 주제

**Context Engineering for Tool-Using Coding Agents**
부제: **Tool Calling 내부 구조부터 MCP Server 구현과 Coding Agent 연결까지**

---

## 이번 주 핵심 메시지

이번 주의 핵심은 단순히 “프롬프트를 잘 쓰는 법”이 아니라,

> **모델 호출 직전에 어떤 context를 구성하고, 어떤 tool schema를 제공하고, 어떤 runtime이 실행을 담당하며, 그 결과를 어떻게 다시 context에 넣는가**

를 보는 것이다.

즉, 이번 주차의 주제는 **Prompting Deep Dive**라기보다 **Context Engineering Deep Dive**에 가깝다.

Week 2에서 이미 모델과 실행 주체를 분리해서 봤고, “LLM은 tool을 직접 실행하지 않고 실행 요청에 해당하는 structured output을 만들며, runtime이 이를 파싱하고 실행한다”는 구조를 잡았다. 이번 주에는 이 구조가 실제 framework와 coding agent 안에서 어떻게 구현되는지를 뜯어보는 것이 목표다.

---

# 1. Week 2 Recap: LLM은 실행하지 않는다

## 목표

Week 2에서 다뤘던 tool calling / MCP / skill의 기본 구조를 짧게 복습한다.

## 다룰 내용

- LLM은 이전 token / context를 보고 다음 출력을 생성한다.
- LLM은 직접 파일을 수정하거나 API를 호출하지 않는다.
- 모델은 tool call에 해당하는 **표현**을 출력한다.
- runtime / host / client가 그 표현을 읽고 실제 tool을 실행한다.
- 실행 결과는 다시 context로 들어간다.
- 이 루프가 agent처럼 보이는 행동을 만든다.

## 핵심 문장

> **LLM은 실행하지 않는다. LLM은 실행하라는 표현을 출력하고, runtime이 실행한다.**

## 연결 포인트

Week 2에서는 이 구조를 개념적으로 봤다면, Week 5에서는 이 구조를 실제 framework 코드와 MCP server 연결 흐름으로 본다.

---

# 2. Prompting에서 Context Engineering으로

## 목표

“프롬프트를 어떻게 쓰느냐”보다 더 큰 문제인 **context 구성 문제**를 이해한다.

## 다룰 내용

- Prompting과 Context Engineering의 차이
- coding agent가 모델에게 실제로 제공하는 context의 종류
- 왜 같은 모델이어도 context 구성에 따라 결과가 달라지는가
- tool description / schema도 context라는 점
- AGENTS.md, CLAUDE.md, config, memory, tool list가 모두 context engineering의 일부라는 점

## Context의 종류

| 종류                 | 예시                                                |
| -------------------- | --------------------------------------------------- |
| Instruction context  | system prompt, AGENTS.md, CLAUDE.md, project rule   |
| Conversation context | message history, previous state, summary            |
| Tool context         | tool name, description, input schema, output schema |
| Execution context    | working directory, permission, sandbox, env var     |
| Retrieved context    | 문서 검색 결과, repo context, external API result   |
| Policy context       | approval rule, allow/ask/deny, trust boundary       |

## 핵심 문장

> **Prompting은 문장을 쓰는 문제이고, Context Engineering은 모델이 판단하기 전에 무엇을 보여줄지 설계하는 문제다.**

---

# 3. Tool Calling Lifecycle Deep Dive

## 목표

Tool calling이 내부적으로 어떤 단계로 이루어지는지 공통 lifecycle을 잡는다.

## 다룰 단계

```text
1. Tool declaration
2. Tool schema / metadata 생성
3. Tool registry에 등록
4. Model call 시 tools를 context에 포함
5. Model이 tool call 생성
6. Runtime이 name / arguments 파싱
7. Schema validation / policy check
8. Dispatcher가 실제 tool 실행
9. Tool result 반환
10. Tool result를 다시 model context에 삽입
11. Model이 다음 tool call 또는 final answer 생성
```

## 수업에서 강조할 부분

- tool은 그냥 Python function이 아니라 model / runtime / executor 사이의 contract다.
- tool schema는 모델이 사용할 수 있는 “행동 후보 목록”이다.
- tool description이 애매하면 모델은 잘못된 tool을 고를 수 있다.
- argument schema가 부정확하면 runtime 단계에서 validation 실패가 난다.
- tool result를 어떻게 context에 넣느냐에 따라 다음 reasoning이 달라진다.

## 핵심 문장

> **Tool calling은 함수 하나를 부르는 일이 아니라, schema → model output → parsing → validation → execution → observation으로 이어지는 runtime loop다.**

---

# 4. Tool Schema는 Contract다

## 목표

Tool schema가 왜 중요한지, 그리고 좋은 schema와 나쁜 schema의 차이를 본다.

## 다룰 내용

- tool name
- description
- input schema
- required / optional parameter
- output shape
- structured output
- error handling
- read tool / write tool 구분
- 언제 이 tool을 써야 하는지
- 언제 이 tool을 쓰면 안 되는지

## 좋은 tool schema의 조건

| 항목     | 좋은 예                                         |
| -------- | ----------------------------------------------- |
| 이름     | `search_project_docs`, `summarize_test_failure` |
| 설명     | 짧지만 사용 조건이 명확함                       |
| argument | type, required 여부가 명확함                    |
| output   | predictable한 구조                              |
| safety   | read/write 여부가 드러남                        |
| failure  | 실패 시 어떤 error를 반환할지 정의됨            |

## 나쁜 tool schema의 예

- `do_task`
- `helper`
- `run`
- 설명이 너무 길거나 모호한 tool
- read/write 권한이 섞여 있는 tool
- parameter 이름이 `input`, `data`, `text`처럼 너무 추상적인 tool
- output 형태가 매번 달라지는 tool

## 핵심 문장

> **Schema는 JSON 모양의 문서가 아니라, model ↔ runtime ↔ tool 사이의 계약이다.**

---

# 5. Framework별 Tool Calling 구현 보기

## 목표

같은 tool calling lifecycle이 실제 Python framework에서 어떻게 구현되는지 본다.

## 추천해서 볼 framework

### 1. OpenAI Agents SDK / Responses API

볼 포인트:

- function tool 선언
- hosted tool / MCP tool 연결
- model output에서 tool call이 어떻게 표현되는지
- tool call 결과가 다시 response context에 어떻게 들어가는지
- tracing / handoff / session과 연결되는 지점

OpenAI Agents SDK 문서에서도 MCP는 application이 tools와 context를 language model에 노출하는 표준 방식으로 설명되고, stdio / streamable HTTP / SSE 등 여러 transport를 지원하는 구조로 다뤄진다. ([OpenAI][1])

---

### 2. PydanticAI

볼 포인트:

- Python function을 typed tool로 등록하는 방식
- Pydantic schema 기반 validation
- message history
- deferred tool / approval flow
- 실패했을 때 error를 모델에게 어떻게 다시 전달하는지

---

### 3. LangChain / LangGraph

볼 포인트:

- agent loop
- tool registry
- middleware
- state / memory / store
- context engineering 관점
- workflow와 agent의 차이

---

### 4. Coding Agent 쪽 예시

후보:

- Codex CLI
- Claude Code
- OpenCode
- Goose
- Cline

볼 포인트:

- MCP server를 어디에 등록하는가
- config 파일은 어떤 역할을 하는가
- permission / approval은 어디서 처리되는가
- tool list가 어떻게 모델에게 노출되는가
- built-in tool과 MCP tool은 runtime 관점에서 어떻게 합쳐지는가

Codex는 MCP 설정을 기본적으로 `~/.codex/config.toml`에 저장하고, trusted project에서는 `.codex/config.toml`로 project-scoped 설정도 둘 수 있다. 또 CLI 명령이나 config 파일 편집을 통해 MCP server를 등록할 수 있다. ([OpenAI Developers][2])

Claude Code의 경우 permission은 Bash, Read, Edit, WebFetch, MCP 등 tool 접근을 제어하는 층이고, sandboxing은 Bash command와 child process의 filesystem / network 접근을 OS-level로 제한하는 보완적 보안층으로 설명된다. ([Claude][3])

---

# 6. Coding Agent에서 Context Engineering 보기

## 목표

Coding agent가 단순히 “좋은 프롬프트를 쓰는 도구”가 아니라, context / tool / permission / runtime을 조합하는 시스템이라는 점을 본다.

## 다룰 내용

- AGENTS.md / CLAUDE.md / project rule
- repo file tree
- current working directory
- git diff
- terminal output
- test failure log
- tool list
- MCP server tools
- approval / permission
- sandbox
- memory / summary / compaction

## 예시 질문

수업 중 던질 만한 질문:

```text
1. coding agent는 지금 어떤 파일을 볼 수 있는가?
2. 어떤 tool을 사용할 수 있는가?
3. 어떤 tool은 승인 없이 실행되고, 어떤 tool은 승인이 필요한가?
4. MCP server에서 가져온 tool은 built-in tool과 어떻게 다르게 취급되는가?
5. 모델에게 tool description을 너무 많이 주면 어떤 문제가 생기는가?
6. context를 줄이면 성능이 좋아지는 경우와 나빠지는 경우는 언제인가?
```

## 핵심 문장

> **Coding agent의 성능은 모델만으로 결정되지 않는다. 어떤 context와 tool contract를 제공했는지가 거의 절반이다.**

---

# 7. MCP Deep Dive: MCP는 어디에 꽂히는가

## 목표

MCP를 “붙이면 되는 플러그인”이 아니라, host / client / server 사이의 protocol layer로 이해한다.

## 먼저 잡을 구조

```text
User
 ↓
Coding Agent / Host App
 ↓
MCP Client
 ↓
MCP Server
 ↓
External System / Local Files / API / DB
```

## 다룰 actor

| Actor           | 역할                                          |
| --------------- | --------------------------------------------- |
| Host            | 사용자가 직접 쓰는 AI app 또는 coding agent   |
| MCP Client      | Host 안에서 MCP server와 통신하는 client      |
| MCP Server      | tools / resources / prompts를 제공하는 server |
| LLM             | tool call 의도를 생성하는 모델                |
| External System | 파일, DB, API, SaaS, 문서 저장소 등           |

## 핵심 문장

> **모델이 MCP server에 직접 packet을 보내는 것이 아니라, runtime의 MCP client가 모델의 tool call 의도를 MCP protocol message로 바꾼다.**

---

# 8. MCP Lifecycle

## 목표

MCP server가 “그냥 실행되는 것”이 아니라, 연결 시작 시 handshake와 capability negotiation을 거친다는 점을 이해한다.

## 다룰 흐름

```text
1. MCP server process 시작 또는 remote endpoint 연결
2. client → server: initialize
3. protocol version 협상
4. capability negotiation
5. server info / client info 교환
6. operation phase 진입
7. tools/list, resources/list, prompts/list 등 수행
8. tools/call 등 실제 invocation 수행
9. shutdown
```

MCP lifecycle은 initialization, operation, shutdown 단계로 나뉘고, initialization 단계에서는 protocol version compatibility, capability negotiation, implementation detail 교환이 이루어진다. ([Model Context Protocol][4])

## 핵심 문장

> **MCP server를 붙인다는 것은 config에 command를 적는 것에서 끝나는 게 아니라, client-server lifecycle과 capability negotiation이 시작된다는 뜻이다.**

---

# 9. MCP Server Capabilities

## 목표

MCP server가 제공할 수 있는 능력들을 구분한다.

## 서버 측 주요 capability

| Capability | 설명                                 |
| ---------- | ------------------------------------ |
| Tools      | 실행 가능한 기능                     |
| Resources  | 읽을 수 있는 context/data            |
| Prompts    | 재사용 가능한 prompt template        |
| Logging    | server-side log 전달                 |
| Completion | prompt/resource argument 자동완성 등 |

## 클라이언트 측 주요 capability

| Capability  | 설명                                                   |
| ----------- | ------------------------------------------------------ |
| Roots       | client가 server에게 알려주는 접근 가능한 root boundary |
| Sampling    | server가 client를 통해 LLM sampling을 요청하는 기능    |
| Elicitation | server가 사용자 입력을 요청하는 interactive flow       |

## 이번 주 본편에서 깊게 볼 것

- tools
- resources
- prompts
- lifecycle
- tools/list
- tools/call
- stdio transport
- coding agent 연결

## branch / 심화로 뺄 것

- OAuth authorization
- remote MCP deployment
- roots detail
- sampling detail
- elicitation detail
- prompt injection hardening
- enterprise permission policy

MCP tools 스펙에서는 server가 external system과 상호작용할 수 있는 tool을 노출할 수 있고, 각 tool은 name과 schema metadata를 가진다고 설명한다. 또한 안전을 위해 tool invocation에 human-in-the-loop confirmation을 제공하는 것을 권장한다. ([Model Context Protocol][5])

---

# 10. MCP Tool Discovery와 Invocation

## 목표

MCP server에 있는 tool이 coding agent에 어떻게 노출되고 실행되는지 본다.

## 흐름

```text
1. Coding agent config에 MCP server 등록
2. Host가 MCP client 준비
3. MCP server 실행
4. initialize
5. capability negotiation
6. tools/list
7. tool name / description / inputSchema 수신
8. runtime이 tool spec을 model context에 포함
9. model이 tool call 생성
10. runtime이 MCP tools/call 요청 생성
11. MCP server가 실제 작업 실행
12. result 반환
13. runtime이 result를 context에 삽입
14. model이 다음 행동 또는 final answer 생성
```

OpenAI Responses API의 MCP guide도 remote MCP server를 tools parameter에 지정하면 API가 server에서 tool list를 가져오고, tool definitions를 context에 유지해 latency를 줄일 수 있다고 설명한다. ([OpenAI Developers][6])

## 핵심 문장

> **MCP의 tools/list는 tool discovery이고, tools/call은 실제 invocation이다.**

---

# 11. MCP Server 직접 만들기

## 목표

단순히 MCP를 설명하는 것이 아니라, 실제로 사용 가능한 MCP server를 하나 만들어본다.

## 실습 방향

기본은 **local stdio MCP server**로 잡는 게 좋다.
Remote HTTP나 OAuth는 이번 주 본편 과제에서는 너무 무거울 수 있으므로 bonus로 둔다.

## 만들 server 예시

### 추천 1. `study-notes-mcp`

스터디 자료를 검색하고 week별 요약을 제공하는 MCP server.

가능한 tools:

```text
search_notes(query, week?)
get_week_outline(week)
summarize_week(week)
create_assignment_draft(topic, difficulty)
```

가능한 resources:

```text
notes://week/2
notes://week/5
outline://current
```

가능한 prompts:

```text
generate_week_recap
convert_outline_to_discord_notice
create_homework_guide
```

이 아이디어는 지금 스터디 자료와 가장 잘 연결된다. Week 2 자료에서도 tool / MCP / skill을 구조적으로 정리했고, 이번 Week 5에서는 그 구조를 실제 MCP server로 구현하는 흐름으로 확장할 수 있다.

---

### 추천 2. `repo-context-mcp`

현재 repo의 상태를 coding agent에게 제공하는 MCP server.

가능한 tools:

```text
get_git_status()
summarize_recent_diff()
find_todos()
summarize_test_failures(log_path)
```

가능한 resources:

```text
repo://current/status
repo://current/todos
repo://current/test-log
```

---

### 추천 3. `docs-search-mcp`

특정 docs 폴더나 Notion export를 검색하는 MCP server.

가능한 tools:

```text
search_docs(query)
get_doc(path)
summarize_doc(path)
```

---

# 12. 과제 안내

## 과제명

**나만의 MCP Server 만들고 Coding Agent에 붙여오기**

## 과제 목표

toy function 하나 만드는 데서 끝내지 않고, 실제 coding agent에서 쓸 법한 context/tool provider를 만든다.

## 최소 요구사항

| 항목                 | 요구사항                                                            |
| -------------------- | ------------------------------------------------------------------- |
| MCP server           | Python 또는 TypeScript SDK로 구현                                   |
| tool                 | 최소 2개 이상                                                       |
| resource 또는 prompt | 가능하면 1개 이상                                                   |
| schema               | inputSchema를 명확히 작성                                           |
| error handling       | 잘못된 입력, 파일 없음, 빈 결과 처리                                |
| 연결                 | Codex CLI / Claude Code / OpenCode / Goose / Cline 중 하나에 붙이기 |
| demo                 | agent가 tool을 발견하고 호출한 transcript 제출                      |
| 보안 메모            | read/write 여부, 권한, env var, 위험 요소 정리                      |

## 제출물

```text
1. MCP server repo 또는 코드
2. tool 목록과 schema 설명
3. coding agent 연결 config
4. 실행 screenshot 또는 transcript
5. 어떤 상황에서 쓸 수 있는 server인지 설명
6. 보안/권한 관련 짧은 메모
```

## 보너스

- remote HTTP MCP server로 배포
- OAuth / token auth 적용
- tool output에 structuredContent 적용
- resource / prompt까지 구현
- MCP Inspector로 테스트 로그 첨부
- approval이 필요한 write tool 구현

---

# 13. PlayMCP Case Study

## 목표

MCP가 developer-facing protocol을 넘어서 product / platform / marketplace처럼 시도될 때 어떤 문제가 생기는지 토론한다.

## 다룰 질문

```text
1. MCP server를 일반 사용자가 직접 고르고 붙일 수 있을까?
2. tool marketplace는 누가 신뢰성을 보장해야 할까?
3. auth와 permission을 사용자가 이해할 수 있을까?
4. MCP server description 자체가 prompt injection surface가 될 수 있지 않을까?
5. developer tool로는 좋은데 consumer product로는 왜 어려울 수 있을까?
6. coding agent에서는 MCP가 자연스러운데, 일반 챗봇 UX에서는 어떻게 보일까?
```

## 핵심 문장

> **MCP는 protocol로는 강력하지만, product로 만들면 auth, trust, permission, UX 문제가 바로 튀어나온다.**

---

# 14. 이번 주 마무리

## 참가자가 가져가야 할 것

이번 주가 끝나면 아래를 설명할 수 있어야 한다.

```text
1. Tool calling은 LLM 마법이 아니라 runtime loop다.
2. Prompting은 context engineering의 일부다.
3. Tool schema는 model/runtime/tool 사이의 contract다.
4. MCP server는 tools/resources/prompts를 표준 방식으로 노출한다.
5. Coding agent는 MCP client를 통해 MCP server를 붙인다.
6. MCP server를 직접 만들고 coding agent에 연결할 수 있다.
7. 강력한 tool일수록 permission, approval, sandbox가 중요하다.
```

---

# 디코 공지용 긴 버전

아래는 그대로 복붙 가능한 버전.

```md
@everyone

이번 주 AI Agent Study는 Week 5로 진행됩니다.

## Week 5 주제

**Context Engineering for Tool-Using Coding Agents**
부제: **Tool Calling 내부 구조부터 MCP Server 구현과 Coding Agent 연결까지**

이번 주는 단순히 “프롬프트를 잘 쓰는 법”을 보는 시간이 아닙니다.

우리가 흔히 prompting이라고 부르는 것들 중 상당수는 사실
**모델 호출 직전에 어떤 context를 구성하고, 어떤 tool schema를 제공하고, 어떤 실행 결과를 다시 context에 넣을 것인가**
라는 문제에 가깝습니다.

그래서 이번 주에는 prompting을 더 넓은 관점인 **context engineering**으로 보고,
이 관점에서 tool calling과 MCP가 실제 coding agent 안에서 어떻게 동작하는지 살펴보려고 합니다.

---

## 이번 주 핵심 질문

이번 주에는 아래 질문들에 답할 수 있게 되는 것을 목표로 합니다.

1. LLM은 tool을 직접 실행하는가, 아니면 실행 요청을 표현하는가?
2. Tool calling 내부에서는 실제로 어떤 일이 일어나는가?
3. Tool schema는 왜 단순 JSON이 아니라 contract인가?
4. Python agent framework들은 tool calling을 어떻게 구현하는가?
5. Coding agent에서 tool / context / permission / config는 어떻게 연결되는가?
6. MCP server는 coding agent에 어떤 방식으로 꽂히는가?
7. MCP server는 tools / resources / prompts를 어떻게 제공하는가?
8. 우리가 직접 MCP server를 만들면 coding agent가 어떻게 이를 발견하고 호출하는가?

---

## 진행 흐름

### 1. Week 2 Recap

먼저 Week 2에서 다뤘던 내용을 짧게 복습합니다.

핵심은 다시 이 문장입니다.

> LLM은 tool을 직접 실행하지 않는다.
> LLM은 실행하라는 structured output을 만들고,
> runtime / client / host가 이를 파싱해서 실제 tool을 실행한다.

즉, agent는 마법이 아니라
**model output + runtime execution + context management + tool integration**
의 조합입니다.

---

### 2. Prompting이 아니라 Context Engineering으로 보기

이번 주부터는 prompting을 단순히 “말을 잘 쓰는 기술”로 보지 않고,
coding agent가 모델에게 무엇을 보여주는지 설계하는 문제로 봅니다.

다룰 context 예시는 다음과 같습니다.

- system prompt
- AGENTS.md / CLAUDE.md
- project rule
- message history
- memory summary
- file tree
- git diff
- terminal output
- tool list
- tool schema
- MCP server tools
- permission / approval rule
- sandbox / environment 정보

즉, coding agent의 성능은 모델만으로 결정되지 않고
**모델에게 들어가는 context와 tool contract가 어떻게 설계되어 있는지**
에 크게 영향을 받습니다.

---

### 3. Tool Calling 내부 구조 Deep Dive

그 다음에는 tool calling이 실제로 어떤 단계로 일어나는지 봅니다.

대략적인 흐름은 다음과 같습니다.

1. tool declaration
2. schema / metadata 생성
3. registry 등록
4. model call 시 tool spec을 context에 포함
5. model이 tool call 생성
6. runtime이 name / arguments 파싱
7. schema validation / policy check
8. dispatcher가 실제 tool 실행
9. tool result 반환
10. result를 다시 model context에 삽입
11. model이 다음 tool call 또는 final answer 생성

여기서 중요한 점은,
tool calling은 함수 하나를 부르는 일이 아니라
**schema → parsing → validation → execution → observation**
으로 이어지는 runtime loop라는 것입니다.

---

### 4. Python Framework / Coding Agent 내부 보기

이번 주에는 Python 기반 agent framework와 coding agent 예시를 보면서
같은 tool calling 구조가 실제 코드와 설정 안에서 어떻게 구현되는지 볼 예정입니다.

예시 후보:

- OpenAI Agents SDK
- PydanticAI
- LangChain / LangGraph
- Codex CLI
- Claude Code
- OpenCode / Goose / Cline 등

중점적으로 볼 부분은 사용법 암기가 아니라,
각 framework나 coding agent가 아래 요소를 어디에 숨겨놓았는지 찾는 것입니다.

- tool registry
- schema generation
- tool call parsing
- validation
- execution dispatcher
- message history
- tool result injection
- MCP server config
- permission / approval layer

---

### 5. MCP Deep Dive

이후 MCP로 넘어갑니다.

이번 주에는 MCP를 “붙이면 되는 플러그인”이 아니라
**host / client / server 사이의 protocol layer**
로 봅니다.

다룰 내용:

- Host / MCP Client / MCP Server 구분
- stdio MCP server와 remote MCP server 차이
- initialize
- capability negotiation
- tools/list
- tools/call
- tools / resources / prompts
- roots / sampling / elicitation preview
- auth / OAuth는 심화 branch로 분리
- permission / approval / trust boundary

핵심은 다음입니다.

> 모델이 MCP server를 직접 호출하는 것이 아니라,
> coding agent 안의 MCP client가 모델의 tool call 의도를 MCP protocol message로 바꾼다.

---

### 6. MCP Server 직접 만들기

마지막으로 이번 주 과제와 연결해서
실제로 MCP server를 하나 직접 만들어보는 방향으로 갑니다.

기본 목표는 local stdio MCP server입니다.

예시 아이디어:

- 스터디 노트를 검색하는 `study-notes-mcp`
- repo 상태와 TODO를 요약하는 `repo-context-mcp`
- docs 폴더를 검색하는 `docs-search-mcp`
- test failure log를 분석하는 `test-debug-mcp`
- 강의 outline과 과제 초안을 만들어주는 `lecture-builder-mcp`

---

## 이번 주 과제

이번 주 과제는 다음입니다.

**나만의 MCP Server를 만들고, Coding Agent에 붙여오기**

최소 요구사항:

1. Python 또는 TypeScript로 MCP server 구현
2. tool 최소 2개 이상 만들기
3. 가능하면 resource 또는 prompt 1개 이상 추가
4. inputSchema 명확하게 작성하기
5. error handling 넣기
6. Codex CLI / Claude Code / OpenCode / Goose / Cline 중 하나에 연결하기
7. agent가 실제로 tool을 발견하고 호출한 transcript 또는 screenshot 제출
8. read/write 권한, env var, 위험 요소에 대한 짧은 보안 메모 작성

기본 과제는 local stdio MCP server로 진행하고,
remote HTTP / OAuth / 배포는 bonus로 둡니다.

---

## 준비해오면 좋은 것

가능하면 아래 중 하나는 설치하거나 확인해오면 좋습니다.

- Codex CLI
- Claude Code
- OpenCode / Goose / Cline 중 하나
- Python MCP SDK 또는 TypeScript MCP SDK
- 본인이 MCP server로 만들고 싶은 작은 아이디어
- 검색하고 싶은 local docs / notes / repo 하나

아이디어가 없다면 `study-notes-mcp`나 `repo-context-mcp` 쪽으로 진행하면 됩니다.

---

## 이번 주에 가져갈 것

이번 주가 끝나면 최소한 아래를 설명할 수 있는 것이 목표입니다.

- Tool calling은 LLM 마법이 아니라 runtime loop라는 것
- Prompting은 context engineering의 일부라는 것
- Tool schema는 model / runtime / tool 사이의 contract라는 것
- MCP server는 tool / resource / prompt를 표준 방식으로 노출하는 server라는 것
- Coding agent는 MCP client를 통해 MCP server를 붙인다는 것
- 내가 직접 MCP server를 만들고 coding agent에 연결할 수 있다는 것

이번 주는 개념과 구현이 같이 들어가는 회차라 조금 빡셀 수 있지만,
이걸 이해하면 앞으로 coding agent / MCP / agent framework 문서를 볼 때 훨씬 덜 헷갈릴 것 같습니다.
```

---

# 디코 공지용 짧은 버전

```md
@everyone

이번 주 AI Agent Study는 Week 5입니다.

## 주제

**Context Engineering for Tool-Using Coding Agents**
부제: **Tool Calling 내부 구조부터 MCP Server 구현과 Coding Agent 연결까지**

이번 주는 단순 prompting이 아니라,
coding agent가 모델에게 어떤 context / tool schema / permission / runtime state를 제공하는지 보는
**context engineering** 관점으로 진행합니다.

## 이번 주에 볼 내용

1. Week 2 Recap

- LLM은 tool을 직접 실행하지 않는다
- 모델은 tool call 표현을 만들고, runtime이 파싱해서 실행한다
- 실행 결과는 다시 context로 들어간다

2. Tool Calling 내부 구조

- tool declaration
- schema generation
- registry
- model output
- parsing
- validation
- dispatch
- execution
- result injection

3. Framework / Coding Agent 예시

- OpenAI Agents SDK
- PydanticAI
- LangChain / LangGraph
- Codex CLI
- Claude Code
- OpenCode / Goose / Cline 등

4. MCP Deep Dive

- Host / MCP Client / MCP Server
- initialize / capability negotiation
- tools/list
- tools/call
- tools / resources / prompts
- stdio vs remote MCP
- permission / approval / trust boundary

5. 직접 MCP Server 만들기

- local stdio MCP server 구현
- tool 2개 이상 만들기
- coding agent에 연결하기
- 실제 tool invocation 확인하기

## 과제

**나만의 MCP Server를 만들고 Coding Agent에 붙여오기**

최소 요구사항:

- MCP server 구현
- tool 2개 이상
- inputSchema 작성
- error handling
- Codex CLI / Claude Code / OpenCode / Goose / Cline 중 하나에 연결
- 실제 호출 transcript 또는 screenshot 제출
- 짧은 보안 메모 작성

이번 주 목표는
“agent가 tool을 쓴다”를 넘어서,
**tool calling이 runtime에서 어떻게 일어나고 MCP server가 그 구조에 어떻게 연결되는지**
직접 이해하고 구현해보는 것입니다.
```

---

# 운영자용 한 줄 소개

```md
이번 주는 Week 2에서 봤던 tool calling / MCP / skill의 기본 구조를 실제 framework와 coding agent 구현 관점으로 확장해서, tool calling이 runtime 내부에서 어떻게 일어나고 MCP server가 coding agent에 어떤 방식으로 연결되는지 본 뒤, 직접 MCP server를 만들어 붙여보는 회차입니다.
```

---

# 노션 제목 후보

1. **Week 5. Context Engineering for Tool-Using Coding Agents**
2. **Week 5. Tool Calling Internals and MCP Server Implementation**
3. **Week 5. Prompting을 넘어 Context Engineering으로**
4. **Week 5. MCP Server를 직접 만들고 Coding Agent에 붙이기**
5. **Week 5. Tool Schema, Runtime Loop, MCP Client/Server**

내 기준으로는 1번이 제일 좋고, 노션 제목은 이렇게 추천:

```md
# Week 5. Context Engineering for Tool-Using Coding Agents

## Tool Calling 내부 구조부터 MCP Server 구현과 Coding Agent 연결까지
```

---

# 과제 공지 따로 뺀 버전

```md
## Week 5 과제

이번 주 과제는 다음입니다.

**나만의 MCP Server를 만들고 Coding Agent에 붙여오기**

목표는 단순 toy function이 아니라,
실제로 coding agent에서 쓸 법한 작은 context/tool provider를 만들어보는 것입니다.

### 최소 요구사항

1. Python 또는 TypeScript로 MCP server 구현
2. tool 최소 2개 이상 만들기
3. 가능하면 resource 또는 prompt 1개 이상 추가
4. inputSchema 명확하게 작성
5. error handling 포함
6. Codex CLI / Claude Code / OpenCode / Goose / Cline 중 하나에 연결
7. agent가 실제로 tool을 발견하고 호출한 transcript 또는 screenshot 제출
8. read/write 권한, env var, 위험 요소에 대한 짧은 보안 메모 작성

### 추천 아이디어

- `study-notes-mcp`: 스터디 노트 검색 / week별 요약
- `repo-context-mcp`: git status, diff, TODO, test failure 요약
- `docs-search-mcp`: local docs 폴더 검색
- `test-debug-mcp`: test log 분석
- `lecture-builder-mcp`: 강의 outline / 과제 초안 생성

기본은 local stdio MCP server로 진행합니다.
Remote HTTP, OAuth, 배포, structured output, MCP Inspector 테스트는 bonus입니다.
```

이대로 쓰면 이번 주차의 내러티브가 꽤 선명해져.
**Week 2가 “구조를 이해하는 회차”였다면, Week 5는 “그 구조를 실제 framework와 MCP server 구현으로 확인하는 회차”**로 잡히는 느낌이야.

[1]: https://openai.github.io/openai-agents-python/mcp/ "Model context protocol (MCP) - OpenAI Agents SDK"
[2]: https://developers.openai.com/codex/mcp "Model Context Protocol – Codex | OpenAI Developers"
[3]: https://code.claude.com/docs/en/permissions "Configure permissions - Claude Code Docs"
[4]: https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle "Lifecycle - Model Context Protocol"
[5]: https://modelcontextprotocol.io/specification/2025-11-25/server/tools "Tools - Model Context Protocol"
[6]: https://developers.openai.com/api/docs/guides/tools-connectors-mcp "MCP and Connectors | OpenAI API"
