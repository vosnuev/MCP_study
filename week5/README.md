# Week 5

현재 Week 5의 메인 기준 문서는 [week5_tool_using_agents_research_summary.md](./slide_generation/week5_tool_using_agents_research_summary.md) 입니다.

기존에 만들어 둔 일부 `context engineering` 중심 문서들은 지금 기준으로는 framing이 넓거나 오래된 초안에 가깝습니다.
앞으로는 이 문서를 기준으로 Week 5 구조를 다시 맞추는 것이 맞습니다.

## 현재 기준 프레이밍

- broad context engineering 전체를 훑는 회차가 아니라,
- **tool-using AI agents / tool calling internals / MCP attachment** 를 보는 회차로 잡습니다.
- Week 2에서 다룬 `LLM does not execute` 구조를 프레임워크 / 제품 / 프로토콜 레벨로 확장합니다.
- 최종 목적은 **직접 MCP server를 만들고 agent / coding agent에 붙여보는 것**입니다.

## 우선 읽을 문서

1. [week5_tool_using_agents_research_summary.md](./slide_generation/week5_tool_using_agents_research_summary.md)
2. [reference/README.md](./reference/README.md)
3. [labs/README.md](./labs/README.md)
4. [assignment/README.md](./assignment/README.md)

## 문서 상태

- `canonical`
  [week5_tool_using_agents_research_summary.md](./slide_generation/week5_tool_using_agents_research_summary.md)
- `reference / working docs`
  [reference/README.md](./reference/README.md), [labs/README.md](./labs/README.md)
- `older framing / provisional`
  [slide_generation/Raw.md](./slide_generation/Raw.md), [slide_generation/week5_context_engineering_slide_blueprint.md](./slide_generation/week5_context_engineering_slide_blueprint.md), [chapter_notes](./chapter_notes/README.md)

## 이번 주 구조

- [chapter_notes](./chapter_notes/README.md)
  예전 초안 기준 placeholder. summary 기준으로 재작성 필요
- [slide_generation](./slide_generation/README.md)
  메인 research summary와 예전 초안들
- [labs](./labs/README.md)
  PRD 기반 lab 1~4 notebook scaffold
- [assignment](./assignment/README.md)
  Python stdio MCP server 과제와 template
- [reference](./reference/README.md)
  OSS framework / coding agent codebase를 로컬에 받아서 뜯어보는 작업 공간

## 메모

- 앞으로 chapter note나 slide용 파생 문서는 모두 summary 문서의 결정사항을 기준으로 갱신하는 편이 좋습니다.
- `context engineering`이라는 말은 umbrella concept로만 두고, 메인 제목/서사는 `tool-using AI agents` 쪽으로 좁히는 것이 현재 의도와 맞습니다.
