# Chapter 2. Prompt의 구조와 종류

## 이 장의 핵심 메시지
- 이 장은 `system / user / few-shot / output format` 체크리스트를 외우는 시간이 아닙니다.
- 더 중요한 것은 `instruction hierarchy`, `serialization`, `runtime composition`입니다.
- 즉 prompt engineering의 핵심은 "어떤 instruction을 어떤 layer에 두고, 그 layer가 API와 프레임워크를 지나면서 어떻게 최종 입력으로 합성되는가"를 이해하는 데 있습니다.

## 1. API / 모델 레벨에서는 무엇이 일어나는가
- 사람은 prompt를 system, user, example, context, tool description, output contract처럼 따로 생각합니다.
- 하지만 API와 모델 입장에서는 이것들이 role이 붙은 message list이거나 `instructions`, `messages`, `system_instruction` 같은 구조화된 request body로 들어갑니다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text), [Claude Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages), [Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- 더 밑단에서는 이것이 control token이 포함된 최종 token sequence로 직렬화되어 next-token prediction의 입력이 됩니다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure), [Hugging Face chat templating](https://huggingface.co/docs/transformers/chat_templating))

### 흐름 다이어그램
```mermaid
flowchart LR
    A["Human / App intent<br/>raw text, rules, examples, context"] --> B["Framework / host app<br/>split into instructions, history, tools, retrieval, output schema"]
    B --> C{"Provider API shape"}
    C --> C1["OpenAI<br/>instructions + input[]"]
    C --> C2["Anthropic<br/>system + messages[]"]
    C --> C3["Gemini<br/>system_instruction + contents[]"]
    C1 --> D["Role-tagged message list / structured request"]
    C2 --> D
    C3 --> D
    D --> E["Provider formatter / chat template<br/>control tokens, turn markers, tool blocks"]
    E --> F["Tokenizer -> token IDs"]
    F --> G["LLM inference<br/>next-token prediction over serialized sequence"]
```

이 그림에서 중요한 포인트는 두 가지입니다.
- 사람이 처음에는 raw text처럼 생각하더라도, framework 단계에서 이미 instruction / history / tool / context로 나뉘어 provider request shape로 재조립됩니다.
- LLM은 결국 긴 token sequence를 보지만, 그 sequence는 role과 turn 구조가 반영된 직렬화 결과입니다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))

## 2. OpenAI에서 확인되는 구조
- OpenAI Model Spec은 authority hierarchy를 명시합니다: `root > system > developer > user > guideline`. ([OpenAI Model Spec](https://model-spec.openai.com/2025-10-27.html))
- OpenAI text guide는 `developer` 메시지가 `user`보다 우선한다고 설명합니다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text))
- `instructions`는 현재 응답 생성 요청에만 적용되며, `previous_response_id`를 쓴다고 해서 이전 instructions가 자동 유지되지 않는다는 점도 중요합니다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text))
- `gpt-oss` model card와 Harmony 문서는 실제 special token과 message/channel 포맷을 공개한 사례라서, hierarchy 개념이 실제로 존재한다는 근거가 됩니다. ([gpt-oss model card](https://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai_gpt-oss_model_card.pdf), [OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony))

## 3. Anthropic / Claude에서 확인되는 구조
- Claude Messages API는 기본적으로 stateless합니다. multi-turn conversation에서는 전체 이력을 다시 보냅니다. ([Claude Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages))
- `system`은 보통 별도 parameter로 두고, task-specific instruction은 `user` turn에 넣는 패턴이 강합니다. ([Claude system prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts))
- tool use 문서는 tool schema와 description이 실제 입력 token 비용에 포함된다고 설명합니다. ([Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))
- Anthropic 문서는 tool use를 활성화할 때 provider가 special system prompt를 자동으로 넣는다고도 설명합니다. 즉 API 사용자가 직접 쓴 prompt 외의 provider-side behavior도 존재합니다. ([Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))

## 4. Google Gemini / Gemma에서 확인되는 구조
- Gemini API는 `contents`와 `system_instruction`을 분리합니다. ([Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- SDK chat은 편의 래퍼일 뿐, 기본 generateContent 패턴은 전체 history replay 방식입니다. ([Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- 일부 최신 API는 `previous_interaction_id`처럼 provider-managed state를 제공합니다. ([Gemini Interactions API](https://ai.google.dev/gemini-api/docs/interactions))
- Gemma는 open model답게 formatter와 control token을 더 직접적으로 드러냅니다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))
- 특히 Gemma instruction-tuned 모델은 별도 `system` role 없이 첫 user turn 안에 instruction을 접어 넣는 방식을 씁니다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))

## 5. 프레임워크 / host app 레벨에서는 무엇이 일어나는가
- 실제 agent 앱은 user text 한 줄만 보내지 않습니다.
- 보통 한 요청에 함께 합성되는 것은 다음과 같습니다.
  - static instruction
  - dynamic instruction
  - previous assistant turns
  - tool call / tool result history
  - retrieval / search / memory context
  - output schema
  - provider-specific metadata
- 즉 프레임워크 레벨에서 중요한 것은 "prompt 한 문장을 작성하는 일"보다, message graph를 어떻게 구성하고 어느 provider 형식으로 내보내는가입니다. ([LangChain ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py), [PydanticAI Agent](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/agent/__init__.py))

## 6. 프레임워크별 구현 관점

### OpenAI SDK
- 비교적 얇은 typed transport layer에 가깝습니다. ([openai-python easy_input_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/responses/easy_input_message_param.py))
- `developer`, `system`, `user`, `assistant` 같은 role을 명시적으로 분리합니다. ([openai-python developer message type](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_developer_message_param.py), [openai-python system message type](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_system_message_param.py))
- Responses API에서는 `instructions=`와 `input=`를 나눠 보내는 패턴도 직접 반영합니다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text))

### LangChain
- `SystemMessage`, `HumanMessage`, `AIMessage`, `ToolMessage` 같은 공통 추상화를 제공합니다. ([LangChain ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py))
- `ChatPromptTemplate`가 여러 입력 형식을 받아 최종 `BaseMessage` 리스트로 정리합니다. ([LangChain ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py))
- 다만 provider 차이를 완전히 없애지는 못해서, adapter 코드에서 role semantics와 직렬화 규칙이 다시 살아납니다. ([LangChain OpenAI adapter](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/partners/openai/langchain_openai/chat_models/base.py))

### PydanticAI
- agent runtime 관점에서 `instructions`, `system_prompt`, `tools`, `toolsets`, `history_processors`를 분리합니다. ([PydanticAI Agent](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/agent/__init__.py))
- internal state를 유지한 뒤, OpenAI / Anthropic / Google adapter가 각 provider surface로 다시 투영합니다. ([PydanticAI OpenAI adapter](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/openai.py), [PydanticAI Anthropic adapter](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/anthropic.py), [PydanticAI Google adapter](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/google.py))
- 이 구조는 "하나의 agent state"와 "여러 provider 포맷"을 분리해 생각하기 좋게 해 줍니다. ([PydanticAI messages.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/messages.py), [PydanticAI _agent_graph.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_agent_graph.py))

## 7. 이 장에서 가져가야 하는 설계 원칙
- 높은 authority 층에는 오래 가는 규칙을 둡니다.
  - persona
  - business rule
  - tool-use contract
  - output schema
- 낮은 authority 층에는 매 turn 바뀌는 데이터를 둡니다.
  - user request
  - retrieval snippets
  - search results
  - tool outputs
- retrieval 결과나 웹 문서를 developer / system 층으로 올려 버리면 단순 참고자료가 강한 instruction처럼 취급될 위험이 있습니다.
- 따라서 prompt engineering은 instruction을 잘 쓰는 일, 어느 layer에 둘지 정하는 일, framework가 어떤 request shape로 합성하는지 이해하는 일을 동시에 포함합니다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure), [OpenRouter API overview](https://openrouter.ai/docs/api/reference/overview))

## 참고 자료
- OpenAI Model Spec  
  https://model-spec.openai.com/2025-10-27.html
- OpenAI text generation guide  
  https://developers.openai.com/api/docs/guides/text
- OpenAI Harmony Response Format  
  https://developers.openai.com/cookbook/articles/openai-harmony
- OpenAI gpt-oss model card  
  https://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai_gpt-oss_model_card.pdf
- Claude Messages API  
  https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- Claude system prompts  
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts
- Claude tool use overview  
  https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Gemini text generation  
  https://ai.google.dev/gemini-api/docs/text-generation
- Gemini Interactions API  
  https://ai.google.dev/gemini-api/docs/interactions
- Gemma prompt structure  
  https://ai.google.dev/gemma/docs/core/prompt-structure
- Hugging Face chat templating  
  https://huggingface.co/docs/transformers/chat_templating
- MCP prompts spec  
  https://modelcontextprotocol.io/specification/2024-11-05/server/prompts
