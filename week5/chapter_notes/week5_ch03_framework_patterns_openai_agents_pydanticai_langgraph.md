# Week 5 Ch3. Framework Patterns: OpenAI Agents SDK, PydanticAI, LangGraph

## 한 줄 핵심

세 framework 모두 tool-using agent를 다루지만, 각자 강조하는 층이 다르다.

## 비교 포인트

### OpenAI Agents SDK
- function tool / hosted tool / MCP tool을 같은 프레임에서 다룬다.
- session, tracing, handoff가 연결된다.

### PydanticAI
- typed tool과 validation이 강하다.
- deferred tools, approval, retry 흐름을 읽기 좋다.

### LangGraph
- tool 자체보다 agent loop, state, persistence, HITL이 중심이다.
- workflow와 agent 경계를 설명하기 좋다.

## 읽을 때 볼 질문

1. schema는 어디서 생성되는가?
2. tool call은 어떤 객체 타입으로 표현되는가?
3. validation failure는 모델에게 어떻게 다시 전달되는가?
4. result는 어떤 메시지 형태로 이어지는가?
5. tool layer 밖의 state / memory / HITL은 어디에 놓이는가?
