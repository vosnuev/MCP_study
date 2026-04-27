# Week 5 - Chapter 2
## 내부에서는 어떤 일이 일어나는가: 공통 패턴과 Tool Calling Internals

이 챕터의 목적은 **프레임워크 겉면을 벗겨내고 공통 패턴을 잡는 것**이다.

1챕터가 “겉에서 tool을 어떻게 붙이는가”였다면,  
2챕터는 “그 뒤에서 실제로 무슨 일이 일어나는가”를 보는 파트다.

---

## 0. 이 챕터의 핵심 문장
이번 챕터는 이 한 문장을 증명하는 데 가깝다.

> **LLM은 tool을 직접 실행하지 않는다.  
> LLM은 tool invocation에 해당하는 표현을 만들고, runtime이 이를 파싱해서 실행하고, 결과를 다시 context/history에 넣는다.**

---

## 1. 이 챕터에서 먼저 규정해야 하는 공통 컴포넌트
프레임워크가 달라도 결국 아래 구성 요소들이 반복해서 등장한다.

| 컴포넌트 | 역할 |
|---|---|
| Prompt / Context Assembly | 모델에게 보낼 system/user/history/tool context 구성 |
| Tool Definition | tool name, description, input schema, output shape 정의 |
| Tool Registry / Toolset | 사용 가능한 tool을 모아두는 레이어 |
| Model Adapter / Provider Client | 실제 LLM provider 호출 |
| Output Parser | model output이 text인지 tool call인지 판별 |
| Validator / Policy Gate | args/schema/permission/approval 검사 |
| Dispatcher / Executor | 실제 Python 함수, shell, API, MCP call 실행 |
| Memory / History Layer | 이전 대화, tool results, summaries 저장 |
| Observation / Result Injection | 실행 결과를 다시 모델이 읽을 수 있는 message로 변환 |
| Control Loop | 계속 tool을 더 쓸지, 최종 답변할지 결정하며 반복 |

이 정의를 먼저 고정해 두면 프레임워크마다 이름이 달라도 흔들리지 않는다.

---

## 2. 프레임워크를 벗기면 남는 공통 패턴
이번 주차에서 보고 싶은 공통 패턴은 결국 이거다.

```text
tool definition
→ schema / metadata
→ registry
→ model call
→ tool invocation output
→ parsing
→ validation / approval
→ dispatch
→ execution
→ result injection
→ next model step
```

이걸 조금 더 세밀하게 풀면 아래와 같다.

1. tool을 선언한다  
2. schema/metadata를 만든다  
3. registry/toolset에 등록한다  
4. model call 직전에 tools를 context에 포함한다  
5. model이 tool call 표현을 출력한다  
6. runtime이 name / arguments를 파싱한다  
7. schema validation / permission / approval을 검사한다  
8. dispatcher가 실제 실행 주체를 결정한다  
9. tool 또는 MCP client 또는 shell executor가 실행한다  
10. 결과를 observation/message 형태로 변환한다  
11. history/context에 다시 넣는다  
12. model이 다음 step을 계속할지 final answer를 낼지 결정한다  

---

## 3. 공통 시퀀스 다이어그램
이 챕터에서 가장 중요한 다이어그램은 아래 흐름이다.

```mermaid
sequenceDiagram
    participant User
    participant Runtime
    participant Registry as Tool Registry
    participant Model as LLM
    participant Validator
    participant Executor
    participant Memory

    User->>Runtime: 사용자 요청
    Runtime->>Registry: 사용 가능한 tool 조회
    Registry-->>Runtime: tool definitions / schemas
    Runtime->>Model: messages + tool specs
    Model-->>Runtime: tool invocation 표현(name, args)
    Runtime->>Validator: schema / permission / approval 확인
    Validator-->>Runtime: 실행 가능 여부
    Runtime->>Executor: tool dispatch
    Executor-->>Runtime: tool result
    Runtime->>Memory: tool result / messages 저장
    Memory-->>Runtime: 최신 history
    Runtime->>Model: updated context + tool result
    Model-->>Runtime: 다음 tool call 또는 final answer
    Runtime-->>User: 응답
```

이 다이어그램이 보이면,
프레임워크가 아무리 화려해도 결국 같은 구조를 구현하고 있다는 걸 설명하기 쉽다.

---

## 4. 아주 얇은 최소 구현 예시
프레임워크 없이 보여줄 수 있는 최소 루프는 아래 정도다.

```python
tools = {
    "add": {
        "description": "두 정수를 더한다.",
        "schema": {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"},
            },
            "required": ["a", "b"],
        },
        "fn": lambda a, b: a + b,
    }
}

messages = [
    {"role": "system", "content": "필요하면 tool을 사용하라."},
    {"role": "user", "content": "7 + 5를 계산해줘."},
]

while True:
    response = call_model(messages=messages, tools=tools)

    if response["type"] == "tool_call":
        name = response["name"]
        args = response["arguments"]

        validate_against_schema(args, tools[name]["schema"])
        result = tools[name]["fn"](**args)

        messages.append({
            "role": "assistant",
            "tool_call": {"name": name, "arguments": args},
        })
        messages.append({
            "role": "tool",
            "name": name,
            "content": str(result),
        })
        continue

    if response["type"] == "final":
        print(response["content"])
        break
```

### 이 코드에서 보여줄 핵심
- model call과 tool execution이 분리되어 있다
- tool spec이 model input으로 들어간다
- model output이 structured invocation이면 parse한다
- execution 결과를 다시 messages/history에 넣는다
- 이게 반복되며 agent loop가 된다

---

## 5. 컴포넌트별로 꼭 짚어야 하는 디테일

### 5-1. Tool Definition / Schema
- 그냥 Python function이 아니라 model/runtime/tool 사이 계약
- name/description/input schema가 모호하면 잘못된 tool을 고를 확률이 커짐
- output shape와 error shape까지 생각해야 안정적임

### 5-2. Registry / Toolset
- 모든 tool이 한 번에 model에게 들어가는지
- 조건부/동적/검색 기반으로 들어가는지
- tool surface를 얼마나 줄이는지
이 레이어에서 차이가 남

### 5-3. Output Parsing
- model output을 그냥 text로 볼지
- structured tool call로 볼지
- strict parsing / fallback / retries를 둘지
가 달라짐

### 5-4. Validation / Approval
- args가 schema에 맞는지
- 권한이 필요한 tool인지
- human approval이 필요한지
- deny/allow rules가 있는지
이 단계에서 안전성과 UX가 갈린다

> 이 항목은 한 줄로 끝내면 안 된다.  
> 실제 coding agent의 approval UX, MCP sampling/elicitation의 human-in-the-loop, session-level allow/deny policy가 모두 여기서 갈라진다.  
> 따라서 별도 하위 문서 [week5_02_2_human_in_the_loop_and_approval_patterns.md](./week5_02_2_human_in_the_loop_and_approval_patterns.md) 로 분리해서 다룬다.

### 5-5. Result Injection / History
- result를 어떤 message type으로 넣는지
- tool call과 tool return을 어떻게 pairing하는지
- history trimming/summarization 시 무엇을 보존해야 하는지
가 성능과 안정성에 영향 준다

---

## 6. 프레임워크별 차이점은 어디서 발생하나
공통 패턴은 비슷하지만, 각 프레임워크는 아래 지점에서 차이를 만든다.

| 차이 지점 | 질문 |
|---|---|
| 선언 방식 | decorator? class? toolset? registry object? |
| execution ownership | framework가 실행? provider가 실행? 외부 executor? |
| history model | raw messages? typed messages? state store? |
| context control | middleware / hook / processor / session |
| MCP bridge | agent field? toolset? adapter? workbench? |
| approval model | explicit permission? policy callback? auto approve? |
| tool discovery | static 전체 로드? tool search? deferred loading? |

---

## 7. 문서 기준으로 본 프레임워크별 구현 차이 요약

### 7-1. OpenAI Agents SDK
- Tools를 여러 카테고리로 나눈다: hosted, runtime/local, function tools, agents as tools, Codex tool
- Agent 객체 자체에 `tools`, `mcp_servers`, `mcp_config` 같은 필드가 들어간다
- tool search나 approval gates 같은 higher-level abstraction도 문서화되어 있다

**수업에서 강조할 포인트**  
“tool calling loop를 한 단계 높은 runtime abstraction으로 감싼 대표 예시”

---

### 7-2. PydanticAI
- typed tool / toolset 개념이 명확하다
- history processor를 통해 message history를 직접 제어할 수 있다
- tool discovery metadata도 history에 남는다는 점이 중요하다
- `.defer_loading()`과 deferred tools가 있어 큰 tool surface 문제를 다루기 좋다

**수업에서 강조할 포인트**  
“tool contract + history pair 관리 + MCP toolset”이 한 곳에 잘 드러난다

---

### 7-3. LangChain / LangGraph
- tools는 well-defined input/output을 가진 callable로 다뤄진다
- `create_agent` + middleware 조합으로 high-level agent loop를 제어한다
- LangChain 문서는 agent loop를 model call ↔ tool execution 두 step으로 설명한다
- MCP는 `langchain-mcp-adapters` 같은 adapter 계층을 통해 연결된다

**수업에서 강조할 포인트**  
“agent loop를 구조적으로 설명하기 좋고, 첫 데모 프레임워크로 적합”

---

### 7-4. AutoGen
- Tools를 `autogen_core.tools` 계열로 제공한다
- code execution은 executor abstraction을 명시적으로 둔다
- Docker-based execution 예시가 있어 runtime/executor 분리를 보여주기 좋다
- Core / AgentChat / Extensions 분리가 선명하다

**수업에서 강조할 포인트**  
“tool이 agent가 아니라 executor/extension 구조 속에 배치되는 방식 비교”

---

### 7-5. Claude Agent SDK
- built-in tools, hooks, subagents, MCP, permissions, sessions를 SDK로 노출한다
- Claude Code의 runtime loop를 프로그래머블하게 가져온 형태로 이해하면 된다
- permission mode, allow/deny rules, runtime callback 같은 제어층이 중요하다

**수업에서 강조할 포인트**  
“실제 coding agent product와 거의 같은 runtime이 SDK로 보인다”

---

### 7-6. Google ADK
- LlmAgent builder에 tools를 넣는 구조가 비교적 직관적이다
- runtime 계층(web, CLI, API server)이 문서에서 명확히 분리된다
- MCP toolset / integrations가 아예 별도 축으로 존재한다
- graph-based workflow와 agent runtime을 함께 본다

**수업에서 강조할 포인트**  
“tool call에서 orchestration/runtime으로 확장되는 구조를 보여주기 좋음”

---

### 7-7. CrewAI
- tools는 MCPs, apps, skills, knowledge와 나란히 놓인다
- flows가 long-running / deterministic workflow를 별도로 담당한다
- agent, tools, memory, knowledge, structured outputs를 조합하는 식으로 설명된다

**수업에서 강조할 포인트**  
“tool/MCP/skills/knowledge를 같은 말로 쓰면 안 되는 이유를 보여주기 좋음”

---

## 8. 이 챕터에서 슬라이드로 꼭 박아두면 좋은 표
아래 표는 참가자들의 헷갈림을 많이 줄여준다.

| 레이어 | 질문 | 대표 구성 요소 |
|---|---|---|
| Context Assembly | model에 무엇을 보여줄까 | system prompt, history, tool list |
| Tool Contract | 어떤 행동이 가능한가 | name, description, schema |
| Invocation Parsing | model이 뭘 원한다고 말했는가 | tool call parser |
| Execution | 누가 실제로 행동하는가 | executor, shell, API client, MCP client |
| Observation | 실행 결과를 어떻게 다시 넣는가 | tool result message |
| State / Memory | 무엇을 계속 기억할 것인가 | sessions, history, summaries |
| Safety / Governance | 무엇을 허용/거부할 것인가 | permission, approval, sandbox |

---

## 8-1. Chapter 2.2로 분리할 내용

아래 내용은 이 챕터 본문에서 짧게 언급하고, 별도 chapter 2.2에서 깊게 다룬다.

- tool execution 전 approval gate
- permission / approval / policy / sandbox / audit의 차이
- coding agent의 command approval, file edit approval, session-level trust
- MCP sampling 요청에 대한 human review
- MCP elicitation 요청에 대한 accept / decline / cancel
- progress notification과 cancellation 기반의 long-running workflow 제어

분리하는 이유는 명확하다.  
human-in-the-loop은 단순 UX가 아니라 runtime loop의 control branch이기 때문이다.

---

## 9. 이 챕터에서 아직 깊게 들어가지 않을 것
이 챕터에서 너무 깊게 들어가면 흐름이 깨질 수 있는 것들:

- tracing / observability 세부 구현
- async orchestration deep dive
- evaluation harness
- distributed execution
- auth / sandbox / approval의 enterprise-grade 세부 설계

이건 다음 회차나 심화 파트로 넘기는 게 맞다.

---

## 10. 이 챕터가 끝나면 가져가야 하는 것
- agent framework는 마법이 아니라 공통 runtime loop를 구현한 것이다
- model output / parse / validate / execute / observe / continue 가 핵심 루프다
- tool schema는 그냥 JSON이 아니라 contract다
- history/message layer는 결과를 다시 context로 넣는 핵심 구조다
- 프레임워크별 차이는 공통 패턴 위의 설계 선택 차이다
- approval / permission / HITL은 chapter 2.2에서 별도 runtime control layer로 이어진다

---

## 11. 참고 레퍼런스
- OpenAI Agents SDK Tools / MCP
- PydanticAI Message History / Advanced Tool Features / MCP Client
- LangChain Tools / Context Engineering / MCP
- AutoGen Tools / Core / Extensions
- Claude Agent SDK Overview / Permissions
- Google ADK Runtime / Tools / MCP Toolset
- CrewAI Agents / Tools / Flows

## 12. 공식 문서 URL
- OpenAI Agents SDK Tools: https://openai.github.io/openai-agents-python/tools/
- OpenAI Agents SDK MCP: https://openai.github.io/openai-agents-python/mcp/
- PydanticAI Message History: https://pydantic.dev/docs/ai/core-concepts/message-history/
- PydanticAI Advanced Tool Features: https://pydantic.dev/docs/ai/tools-toolsets/tools-advanced/
- PydanticAI MCP Client: https://pydantic.dev/docs/ai/mcp/client/
- LangChain Tools: https://docs.langchain.com/oss/python/langchain/tools
- LangChain Context Engineering: https://docs.langchain.com/oss/python/langchain/context-engineering
- LangChain MCP: https://docs.langchain.com/oss/python/langchain/mcp
- AutoGen Tools: https://microsoft.github.io/autogen/stable//user-guide/core-user-guide/components/tools.html
- AutoGen Overview: https://microsoft.github.io/autogen/stable/
- Claude Agent SDK Overview: https://code.claude.com/docs/en/agent-sdk/overview
- Claude Agent SDK Permissions: https://code.claude.com/docs/en/agent-sdk/permissions
- Google ADK Runtime: https://adk.dev/runtime/
- Google ADK MCP: https://adk.dev/mcp/
- CrewAI Tools: https://docs.crewai.com/en/concepts/tools
- CrewAI Docs: https://docs.crewai.com/
