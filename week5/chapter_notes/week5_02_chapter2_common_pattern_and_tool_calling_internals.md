# Week 5 - Chapter 2
## 내부에서는 어떤 일이 일어나는가: 공통 패턴과 Tool Calling Internals

## 1. 이 챕터의 역할

1챕터가 framework의 바깥쪽 DX와 선언 surface를 봤다면, 2챕터는 껍데기를 벗겨서 공통 runtime을 본다.

이번 챕터의 핵심은 프레임워크별 문법 차이에 가려진 공통 패턴을 드러내는 것이다.

---

## 2. 이 챕터의 핵심 문장

> LLM은 tool을 직접 실행하지 않는다.  
> LLM은 tool invocation에 해당하는 구조화된 출력을 만들고, runtime이 이를 파싱하고 검증하고 실행하고, 그 결과를 다시 history/context에 넣는다.

이 문장을 끝까지 밀고 가면 tool calling internals 설명이 거의 완성된다.

---

## 3. 먼저 고정해야 하는 공통 컴포넌트

프레임워크가 달라도 아래 부품은 거의 항상 등장한다.

| 컴포넌트 | 역할 |
|---|---|
| Prompt / Context Assembly | system, user, history, tool descriptions를 묶어 model call payload를 만든다 |
| Tool Definition | name, description, input schema, output contract를 정의한다 |
| Tool Registry / Toolset | 현재 step에서 사용 가능한 도구 목록을 유지한다 |
| Model Adapter | 실제 provider 호출을 감싼다 |
| Output Parser | model output이 plain text인지 tool call인지 판별한다 |
| Validator / Policy Gate | schema, approval, permission, allowlist를 검사한다 |
| Dispatcher / Executor | 실제 Python 함수, subprocess, HTTP API, MCP client를 실행한다 |
| History / Memory Layer | 대화 기록과 tool result를 저장한다 |
| Result Injection Layer | tool result를 다시 model이 읽을 수 있는 message/observation으로 변환한다 |
| Control Loop | 다음 step을 계속할지 종료할지 결정한다 |

이 테이블은 chapter 2 전체의 기준 좌표다.

---

## 4. 공통 패턴을 한 줄로 요약하면

```text
tool declaration
-> schema generation
-> registry assembly
-> model call
-> tool call output
-> parsing
-> validation / approval
-> dispatch
-> execution
-> result injection
-> next model step
```

중요한 점은 tool calling이 "한 번의 호출"이 아니라 "loop" 라는 것이다.

---

## 5. 전체 시퀀스

```mermaid
sequenceDiagram
    participant User
    participant Runtime
    participant Registry
    participant Model
    participant Guard
    participant Executor
    participant Memory

    User->>Runtime: task
    Runtime->>Registry: gather tools
    Registry-->>Runtime: tool definitions / schemas
    Runtime->>Model: messages + tools
    Model-->>Runtime: text or tool call
    Runtime->>Guard: schema / approval / permission check
    Guard-->>Runtime: allowed or blocked
    Runtime->>Executor: execute tool
    Executor-->>Runtime: tool result
    Runtime->>Memory: store tool result
    Memory-->>Runtime: updated history
    Runtime->>Model: messages + tool result
    Model-->>Runtime: next tool call or final answer
    Runtime-->>User: response
```

---

## 6. 아주 얇은 최소 구현

실습 전에 아래 정도의 pseudo-runtime을 보여주면 충분하다.

```python
tools = {
    "add": {
        "description": "Add two integers.",
        "schema": {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"},
            },
            "required": ["a", "b"],
        },
        "handler": lambda a, b: a + b,
    }
}

messages = [
    {"role": "system", "content": "Use tools when needed."},
    {"role": "user", "content": "What is 7 + 9?"},
]

while True:
    tool_specs = [
        {
            "name": name,
            "description": spec["description"],
            "input_schema": spec["schema"],
        }
        for name, spec in tools.items()
    ]

    response = call_model(messages=messages, tools=tool_specs)

    if response["type"] == "final_text":
        print(response["text"])
        break

    if response["type"] == "tool_call":
        tool_name = response["name"]
        tool_args = response["arguments"]

        validate_against_schema(tool_args, tools[tool_name]["schema"])
        require_approval_if_needed(tool_name, tool_args)

        result = tools[tool_name]["handler"](**tool_args)

        messages.append(
            {
                "role": "tool",
                "name": tool_name,
                "content": str(result),
            }
        )
```

이 예시에서 가장 중요한 포인트는 세 가지다.

1. model이 한 일은 tool call structure를 출력한 것뿐이다
2. validation과 execution은 host runtime이 한다
3. tool result는 다시 message/history로 들어간다

---

## 7. 프레임워크 차이는 어디서 생기는가

모든 프레임워크가 같은 loop를 구현하지만, 차이는 아래 지점에서 생긴다.

| 비교 지점 | 설계 차이 예시 |
|---|---|
| Tool declaration | decorator 중심 vs 객체 중심 vs toolset 중심 |
| Schema generation | docstring 기반, type hint 기반, explicit JSON schema 기반 |
| Registry assembly | list, toolset, capability, graph node, workbench |
| Visibility control | static tools vs per-step filtering vs deferred loading |
| Execution model | direct function call, graph node execution, subprocess, remote call |
| Approval model | 없음, inline approval, deferred request, per-tool policy |
| Result reinjection | message append, observation object, event stream, state graph update |
| MCP integration | native field, adapter layer, external workbench, config-driven product runtime |

즉 프레임워크를 비교할 때 "tool call loop가 있냐 없냐"보다 "loop의 각 단계 책임을 어디에 두느냐"를 봐야 한다.

---

## 8. 단계별로 더 자세히 보기

## 8-1. Tool declaration

이 단계는 개발자가 function/class/tool object를 선언하는 곳이다.

대표 질문:

- tool 이름은 어디서 오나?
- description은 docstring에서 오나?
- parameter schema는 type hint에서 자동 생성되나?
- return 값도 schema 관리 대상인가?

이 단계에서 잘못 설계되면 model은 애초에 도구를 잘 선택하지 못한다.

---

## 8-2. Schema generation

도구를 model에게 보여주기 위해서는 최소한 아래가 필요하다.

- stable tool name
- human-readable description
- machine-readable parameter schema
- optional metadata

중요한 함정:

- 함수가 있다고 해서 model이 그 함수를 이해하는 것이 아니다
- runtime이 함수 시그니처를 provider/tool schema 형식으로 바꿔줘야 한다
- 이 변환은 framework가 해 준다

---

## 8-3. Registry assembly

대부분의 혼란은 여기서 시작된다.

tool은 개별 함수인데, runtime은 왜 registry/toolset이 필요한가?

이유:

- 같은 agent에 여러 source의 tool이 섞인다
- local tool, hosted tool, MCP tool, delegated agent tool이 함께 있을 수 있다
- step마다 보여줄 tool을 필터링할 수도 있다
- approval이 필요한 tool과 아닌 tool을 분리할 수도 있다

따라서 registry는 단순 보관함이 아니라 "현재 step에서 model이 볼 행동 공간" 을 정의하는 층이다.

---

## 8-4. Model call

이 단계에서 runtime은 아래를 묶는다.

- system prompt
- user message
- prior history
- tool result history
- available tool specs

즉 model은 "코드" 를 직접 보는 것이 아니라, runtime이 가공한 tool spec을 본다.

---

## 8-5. Output parsing

model output은 보통 아래 셋 중 하나다.

1. final text
2. one or more tool calls
3. provider-specific structured response that runtime must normalize

여기서 중요한 점:

- tool call은 Python function call이 아니다
- name + arguments JSON 같은 구조화된 output이다
- parser가 이 구조를 runtime object로 바꾼다

---

## 8-6. Validation / approval / policy gate

이 단계는 "실행 전에 반드시 있는 문지기" 다.

체크 항목 예시:

- required argument가 모두 있는가
- schema type이 맞는가
- 이 tool이 현재 허용되는가
- 사용자 승인 없이 실행해도 되는가
- sandbox / allowlist를 위반하지 않는가

이 단계가 약하면 agent는 곧바로 위험해진다.

이 항목은 별도 하위 챕터로 분리한다.  
[week5_02_2_human_in_the_loop_and_approval_patterns.md](./week5_02_2_human_in_the_loop_and_approval_patterns.md) 에서는 approval을 UX가 아니라 runtime state transition으로 보고, coding agent의 command/file/MCP tool approval과 MCP sampling/elicitation의 human-in-the-loop을 연결해서 다룬다.

---

## 8-7. Dispatch / execution

실행 주체는 다양하다.

- Python function
- shell executor
- HTTP API client
- database client
- MCP client
- subagent / delegated agent

즉 tool name 하나가 곧바로 동일한 executor를 뜻하지 않는다.

---

## 8-8. Result injection

tool result는 그냥 콘솔에 찍고 끝나는 것이 아니다.

runtime은 결과를 다시 model이 읽을 수 있는 구조로 바꿔서 history에 넣는다.

형태 예시:

- tool message
- observation object
- event stream item
- graph state update

이 단계가 중요하지 않게 보이지만, 실제로는 agent의 다음 추론 품질을 좌우한다.

---

## 8-9. Control loop

tool result가 들어간 뒤 runtime은 다시 model을 호출한다.

그 결과는 둘 중 하나다.

- 추가 tool call
- final answer

즉 tool-using agent는 대부분 multi-turn internal loop다.

---

## 9. 로컬 코드베이스에서 보는 실제 구현 포인트

## 9-1. OpenAI Agents SDK

### 먼저 볼 경로

- `week5/reference/frameworks/openai-agents-python/src/agents/run_internal/run_loop.py`
- `week5/reference/frameworks/openai-agents-python/src/agents/run_internal/turn_resolution.py`
- `week5/reference/frameworks/openai-agents-python/src/agents/agent.py`
- `week5/reference/frameworks/openai-agents-python/src/agents/run_state.py`

### 관찰 포인트

- agent는 선언 surface지만, 실제 loop는 run internal 쪽에 내려가 있다.
- tool parsing, approval candidate key, tool lookup key, run state snapshot 같은 개념이 보인다.
- 이 말은 runtime loop가 "예쁜 decorator" 뒤에 꽤 많은 상태 관리 코드를 숨기고 있다는 뜻이다.

### 수업에서 강조할 메시지

OpenAI Agents SDK도 결국 내부에서는 tool name resolution, JSON input parsing, approval handling, result reinjection을 꽤 명시적으로 처리한다.

---

## 9-2. PydanticAI

### 먼저 볼 경로

- `week5/reference/frameworks/pydantic-ai/docs/tools.md`
- `week5/reference/frameworks/pydantic-ai/docs/toolsets.md`
- `week5/reference/frameworks/pydantic-ai/docs/capabilities.md`
- `week5/reference/frameworks/pydantic-ai/docs/deferred-tools.md`

### 관찰 포인트

- combined toolset 개념이 핵심이다.
- `prepare_tools` 는 visibility를 제어하고, wrapper toolset은 execution을 감싼다.
- deferred tools는 runtime loop를 "중간 중단" 가능한 상태 머신으로 만든다.

### 수업에서 강조할 메시지

PydanticAI는 tool calling loop를 매우 composable한 hook/capability 구조로 노출한다.

---

## 9-3. LangChain / LangGraph

### 먼저 볼 경로

- `week5/reference/frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py`
- `week5/reference/frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/tool_node.py`
- `week5/reference/frameworks/langgraph/libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py`

### 관찰 포인트

- `create_agent` 는 high-level factory다.
- 실제 execution node는 `ToolNode` 다.
- `ToolNode` 내부에는 registration, validation, error handling, argument injection, parallel distribution 흔적이 보인다.

### 수업에서 강조할 메시지

LangGraph는 tool calling loop를 graph node로 드러내기 때문에, runtime anatomy를 설명하기 좋다.

---

## 9-4. AutoGen

### 먼저 볼 경로

- `week5/reference/frameworks/autogen/README.md`
- `week5/reference/frameworks/autogen/python/docs/src/index.md`

### 관찰 포인트

- `AssistantAgent` 에 직접 tools를 주는 단순 surface가 있다.
- MCP는 `McpWorkbench` 라는 lifecycle-managed object로 등장한다.

### 수업에서 강조할 메시지

AutoGen은 tool runtime을 "agent + extension/workbench" 구조로 나눈다.

---

## 9-5. Google ADK

### 먼저 볼 경로

- `week5/reference/frameworks/adk-python/src/google/adk/runners.py`
- `week5/reference/frameworks/adk-python/src/google/adk/flows/llm_flows/base_llm_flow.py`

### 관찰 포인트

- root agent에서 sub agent까지 toolset을 수집한다.
- toolset auth resolution과 cleanup이 독립 concern으로 존재한다.

### 수업에서 강조할 메시지

ADK는 tool loop를 flow/runtime lifecycle과 붙여서 본다.

---

## 10. 어떤 레이어가 무엇을 책임지는가

아래 표는 발표에서 매우 유용하다.

| 레이어 | 책임 |
|---|---|
| Model | 어떤 tool을 어떤 args로 써야 할지 제안 |
| Framework runtime | 제안을 파싱하고 검증하고 실행하고 결과를 다시 넣음 |
| Tool implementation | 실제 side effect 수행 |
| Host product | permissions, sandbox, config, session, UX 제공 |

이 표 하나로 "LLM이 다 하는 것처럼 보이는 환상" 을 깨기 좋다.

---

## 11. 흔한 오해

### 오해 1. 모델이 함수를 직접 호출한다

아니다. 모델은 function call expression에 해당하는 structured output을 낸다.

### 오해 2. tool schema는 provider가 만들어 준다

아니다. 일반적으로 framework/runtime이 개발자 함수 시그니처를 schema로 변환한다.

### 오해 3. tool result는 model 바깥에서 끝난다

아니다. 결과를 다시 context/history에 넣어야 다음 step reasoning이 가능하다.

### 오해 4. approval은 UX 레이어일 뿐이다

아니다. approval은 runtime loop를 분기시키는 제어 로직이다.

---

## 12. 실패 지점도 같이 봐야 한다

tool calling이 망가질 때는 보통 아래 단계 중 하나에서 망가진다.

| 실패 지점 | 예시 |
|---|---|
| Declaration | description이 모호해서 model이 tool을 고르지 못함 |
| Schema | parameter schema가 부정확해 invalid args가 자주 나옴 |
| Parsing | provider output normalization이 어긋남 |
| Validation | schema mismatch, missing field |
| Policy | approval rejection, allowlist 차단 |
| Execution | 실제 tool handler exception |
| Reinjection | result formatting이 나빠 다음 reasoning이 무너짐 |

이 표는 나중에 lab debugging에서도 매우 유용하다.

---

## 13. 챕터 2와 Lab 2의 연결

이번 주 실습에서 framework 없이 직접 loop를 쓰는 이유는 명확하다.

- 프레임워크 abstraction을 걷어내면 공통 runtime loop가 드러난다
- tool calling은 magical capability가 아니라 host-side orchestration이라는 점이 보인다
- MCP를 보기 전에 local function tool runtime을 먼저 분해해야 mental model이 단단해진다

따라서 [../labs/notebooks/02_minimal_tool_calling_runtime.ipynb](../labs/notebooks/02_minimal_tool_calling_runtime.ipynb) 는 chapter 2의 실전판이다.

---

## 14. 이 챕터를 보고 남겨야 하는 결론

1. tool calling의 본질은 model intelligence + runtime orchestration의 결합이다.
2. 공통 loop는 거의 동일하지만, registry/approval/history/MCP integration의 설계 차이가 프레임워크 차이를 만든다.
3. framework를 잘 쓰려면 decorator 문법보다 run loop anatomy를 이해해야 한다.
4. MCP를 이해하려면 먼저 "tool call request와 execution runtime이 분리되어 있다"는 사실이 머리에 박혀 있어야 한다.
5. approval / permission / HITL은 chapter 2.2에서 별도 control layer로 확장해서 봐야 한다.

---

## 15. 다음 챕터로 넘어가는 연결 문장

이제 다음 질문으로 넘어갈 수 있다.

> local tool runtime loop는 알겠는데,  
> 외부 tools/resources/prompts를 host와 server 사이 표준 프로토콜로 붙이려면 어떤 구조가 필요한가?

그 답이 chapter 3의 MCP다.
