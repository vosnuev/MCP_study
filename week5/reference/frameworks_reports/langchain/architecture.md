# LangChain Architecture

## PRD 연결점

LangChain v1의 `create_agent()`는 LangGraph 기반 그래프를 생성한다. 모델 노드가 `AIMessage.tool_calls`를 만들고, 툴 노드가 `BaseTool`을 실행한 뒤 `ToolMessage`를 히스토리에 넣는 구조가 Chapter 2의 공통 루프와 대응된다.

## 소스 근거

| 영역 | 근거 |
| --- | --- |
| Agent factory | `frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py:691`, `:811`, `:883` |
| BaseTool | `frameworks/langchain/libs/core/langchain_core/tools/base.py:405`, `:637`, `:647` |
| StructuredTool | `frameworks/langchain/libs/core/langchain_core/tools/structured.py:40`, `:114` |
| AIMessage tool calls | `frameworks/langchain/libs/core/langchain_core/messages/ai.py` |
| ToolMessage / ToolCall | `frameworks/langchain/libs/core/langchain_core/messages/tool.py:200` |
| OpenAI tool parser | `frameworks/langchain/libs/core/langchain_core/output_parsers/openai_tools.py:102` |
| ToolNode 사용 | `frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py` imports `StateGraph`, `ToolNode` |

## 런타임 객체 모델

- `BaseTool`은 이름, 설명, args schema, `invoke`/`ainvoke` 실행 함수를 가진다.
- `StructuredTool.from_function()`은 Python 함수에서 schema와 실행 콜백을 만든다.
- `create_agent()`는 모델 노드와 툴 노드가 있는 `StateGraph`를 만든다.
- `AIMessage.tool_calls`는 모델별 응답 포맷을 LangChain 내부 표준 툴 호출 목록으로 정규화한다.
- `ToolMessage`는 `tool_call_id`로 어떤 호출에 대한 결과인지 연결한다.

## 툴 호출 시퀀스

1. 사용자는 `create_agent(model, tools=[...])`로 툴 목록을 넘긴다.
2. factory가 모델 노드와 `ToolNode`를 포함하는 그래프를 구성한다.
3. 모델 노드는 툴 정의를 바인딩한 채 모델을 호출한다.
4. 모델 응답이 `AIMessage.tool_calls`를 포함하면 conditional edge가 툴 노드로 이동한다.
5. `ToolNode`가 이름으로 `BaseTool`을 찾고 args schema를 거쳐 실행한다.
6. 결과는 `ToolMessage`로 messages state에 들어가고 그래프는 모델 노드로 돌아간다.

## PRD 관찰점

- LangChain의 agent 루프는 LangGraph 런타임 위의 조립 패턴이다.
- 핵심 레지스트리는 `BaseTool` 목록이고, 메시지 표준화 계층이 provider별 tool call 포맷 차이를 흡수한다.
- MCP는 이 repo의 core agent path에서 직접 핵심 객체가 아니라, 보통 외부 adapter가 `BaseTool`을 만들어 붙이는 위치에 들어간다.

<!-- detail-v2 -->
## 상세 보강

### 개발자가 제공하는 것과 프레임워크가 해주는 것

| 구분 | 개발자가 제공 | LangChain/LangGraph가 생성/관리 |
| --- | --- | --- |
| Agent graph | `create_agent(model=..., tools=[...], system_prompt=...)` | compiled `StateGraph`, model node, tool node, conditional edge |
| Tool | Python function, `BaseTool`, `StructuredTool` | schema inference, `BaseTool.invoke/ainvoke`, `ToolNode` dispatch |
| Context/history | `inputs = {"messages": [...]}` | `AIMessage.tool_calls`, `ToolMessage`, messages state update |
| Provider differences | model identifier/provider | tool call parser and standardized `ToolCall` dict |

### 객체 포함 관계

- User config
  - `model`
  - `tools`
  - `system_prompt`
  - `messages` input state
- Framework graph
  - model node
  - `ToolNode`
  - messages state
  - conditional routing based on `AIMessage.tool_calls`

### DTO와 데이터 흐름

| DTO/객체 | 생산자 -> 소비자 | 주요 필드 |
| --- | --- | --- |
| `ToolCall` | model parser -> `ToolNode` | `name`, `args`, `id` |
| `ToolMessage` | `ToolNode` -> messages state | `tool_call_id`, `content`, status/artifact |
| `BaseTool` | developer/framework -> `ToolNode` | `name`, `description`, `args_schema`, `invoke` |
| `messages` dict | user/framework -> graph nodes | list of role/content/tool messages |

### 코드 스니펫

사용자는 model/tools/system prompt를 넣고, 프레임워크는 graph를 만든다.

```python
# frameworks/langchain/libs/langchain_v1/langchain/agents/factory.py:827
graph = create_agent(
    model="anthropic:claude-sonnet-4-5-20250929",
    tools=[check_weather],
    system_prompt="You are a helpful assistant",
)
inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
```

LangChain 내부 `ToolCall` DTO는 모델별 payload를 공통 shape로 맞춘다.

```python
# frameworks/langchain/libs/core/langchain_core/messages/tool.py:206
class ToolCall(TypedDict):
    name: str
    args: dict[str, Any]
    id: str | None
```

`BaseTool`은 모델에 보일 name/description/schema와 실행 함수를 가진다.

```python
# frameworks/langchain/libs/core/langchain_core/tools/base.py:405
class BaseTool(RunnableSerializable[str | dict | ToolCall, Any]):
    name: str
    description: str
    args_schema: Annotated[ArgsSchema | None, SkipValidation()] = Field(...)
```

### 입력에서 출력까지

1. 개발자는 `create_agent()`에 tools와 messages state를 제공한다.
2. LangChain은 tools를 schema와 실행 가능한 `BaseTool`로 정규화한다.
3. model node가 messages와 tool schema를 LLM에 전달한다.
4. `AIMessage.tool_calls`가 있으면 graph가 `ToolNode`로 이동한다.
5. `ToolNode`가 `ToolCall.name`으로 tool을 찾아 `args`를 넣어 실행한다.
6. `ToolMessage(tool_call_id=...)`가 messages state에 추가되고 model node가 다시 호출된다.

### Context management 관점

개발자는 `messages` state를 입력으로 주지만, tool result가 어떤 `tool_call_id`에 연결되어 다음 model turn에 들어갈지는 LangChain graph가 관리한다. 장기 memory는 graph/checkpointer 또는 외부 memory를 붙여야 한다.
