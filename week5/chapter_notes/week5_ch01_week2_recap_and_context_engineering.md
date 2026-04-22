# Week 5 Ch1. Week 2 Recap and Context Engineering

## 한 줄 핵심

Week 2에서 봤던 `LLM does not execute` 구조를 다시 꺼내고, 이를 context engineering 관점으로 확장한다.

## 이 챕터에서 정리할 것

- LLM은 직접 파일 수정이나 API 호출을 하지 않는다.
- runtime / host / client가 model output을 읽고 실제 action을 수행한다.
- tool description, policy, working directory, AGENTS.md, permission rule도 모두 context다.
- prompting은 context engineering의 일부일 뿐이다.

## 꼭 연결할 질문

1. 같은 모델인데 왜 agent마다 행동이 다른가?
2. 왜 tool list와 tool description이 결과를 크게 바꾸는가?
3. 왜 coding agent는 prompt 한 줄보다 주변 runtime 정보에 더 크게 좌우되는가?

## 다음 챕터로의 연결

이 구조를 이해해야 Ch2에서 tool schema와 runtime loop를 일반론으로 설명할 수 있다.
