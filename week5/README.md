# Week 5

Week 5는 **tool-using coding agent를 context engineering 관점에서 다시 보는 회차**로 잡는 것이 맞습니다.

이번 주는 3개 큰 파트와 1개 실습/과제로 나누는 편이 가장 자연스럽습니다.

## 권장 진행 순서

1. Week 2 recap + context engineering recap
2. tool schema / parsing / execution / result reinjection이라는 runtime loop 정리
3. Python agent framework 내부 구현 비교
4. MCP client / server / lifecycle / capability deep dive
5. coding agent CLI에서 MCP 등록, permission, config, tool exposure가 어떻게 이어지는지 보기
6. framework 없이 tool runtime을 직접 만들어보는 lab
7. Python MCP server를 직접 만들고 coding agent에 붙여보는 과제

## 이번 주 구조

- [chapter_notes](./chapter_notes/README.md)
  본문형 학습 자료와 챕터 분해
- [slide_generation](./slide_generation/README.md)
  슬라이드 설계안, raw 초안, 발표용 흐름
- [labs](./labs/README.md)
  framework-free tool runtime lab + MCP server assignment scaffold
- [reference](./reference/README.md)
  OSS framework / coding agent codebase를 로컬에 받아서 뜯어보는 작업 공간

## 핵심 판단

- 이번 주의 1차 서사는 `prompting`이 아니라 `context engineering`입니다.
- framework 파트는 사용법 소개보다 `schema generation -> parsing -> validation -> execution -> message reinjection`이 어디서 일어나는지 찾는 식으로 가야 합니다.
- MCP 파트는 spec과 SDK를 바탕으로 `host / client / server` 경계를 분리해서 설명해야 합니다.
- coding agent CLI 파트는 `config / instructions / permission / MCP registration / built-in tool + MCP tool merge`를 보는 쪽이 좋습니다.
- lab은 framework 없이 직접 runtime loop를 구현하는 것이고, 과제는 Python stdio MCP server를 만드는 것으로 분리하는 편이 학습 효과가 큽니다.
