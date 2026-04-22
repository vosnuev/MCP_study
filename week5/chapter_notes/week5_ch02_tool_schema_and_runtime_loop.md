# Week 5 Ch2. Tool Schema and Runtime Loop

## 한 줄 핵심

Tool calling은 함수 호출 문법이 아니라, **schema -> parsing -> validation -> execution -> result reinjection**으로 이어지는 runtime loop다.

## 이 챕터에서 정리할 것

- tool declaration
- schema generation
- registry registration
- model-visible metadata
- tool call object representation
- parsing and validation
- dispatcher and executor
- tool result serialization
- result reinjection into message history / context

## 꼭 구분할 것

- model이 하는 일
- runtime이 하는 일
- tool function이 하는 일
- policy / permission layer가 하는 일

## 다음 챕터로의 연결

이 lifecycle을 기준축으로 잡고 나서 OpenAI Agents SDK, PydanticAI, LangGraph를 비교한다.
