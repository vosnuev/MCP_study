# Week 2

![Topic](https://img.shields.io/badge/topic-LLM%20%2F%20Tool%20Use%20%2F%20MCP%20%2F%20Skill-blue)
![Format](https://img.shields.io/badge/format-notes%20%2B%20slides%20%2B%20labs-6f42c1)
![Status](https://img.shields.io/badge/status-ready-2ea44f)

Week 2는 AI agent를 "제품 기능"이 아니라 "구조"로 이해하기 위한 주차입니다.

핵심 질문은 아래 네 가지입니다.

- LLM은 정확히 무엇을 하는가
- tool use는 어떤 loop로 동작하는가
- MCP와 skill은 어디에 위치하는가
- runtime, context, approval, trust boundary는 왜 필요한가

## Main Entry Points

- [`week2_notion_learning_note.md`](./week2_notion_learning_note.md)
  이번 주 수업의 메인 학습 노트입니다. 수업 진행 순서, 개념 설명, 다이어그램, 과제, 참고 링크까지 한 문서에 정리되어 있습니다.
- [`AI_Agent_Structural_Engineering.pptx`](./AI_Agent_Structural_Engineering.pptx)
  발표/강의용 슬라이드입니다.
- [`ai_agent_mcps_reference.md`](./ai_agent_mcps_reference.md)
  MCP 관련 영상과 참고 자료를 수업 관점으로 재분류한 레퍼런스 문서입니다.
- [`tool_calling_generation.md`](./tool_calling_generation.md)
  tool calling 발전 흐름을 generation 단위와 sequence diagram으로 정리한 보조 문서입니다.
- [`labs/README.md`](./labs/README.md)
  Jupyter 기반 실습 프로젝트 안내입니다.

## What Week 2 Covers

이번 주에는 아래 구조를 한 흐름으로 다룹니다.

1. `LLM mental model`
2. `tool use와 execution separation`
3. `context / memory layer`
4. `tool calling evolution`
5. `tool / skill / MCP 구분`
6. `actor map / config / schema / parsing`
7. `MCP low-level picture`
8. `security / trust boundary / approval`

## Recommended Reading Order

1. [`week2_notion_learning_note.md`](./week2_notion_learning_note.md)
2. [`tool_calling_generation.md`](./tool_calling_generation.md)
3. [`ai_agent_mcps_reference.md`](./ai_agent_mcps_reference.md)
4. [`labs/README.md`](./labs/README.md)

이 순서대로 보면 "개념 -> 다이어그램 -> 외부 레퍼런스 -> 직접 실행" 흐름으로 이어집니다.

## Labs

`week2/labs`는 수업 중 바로 써볼 수 있는 실습 프로젝트입니다.

- `01_harmony_style_markers_and_response_parsing.ipynb`
  `chat template -> raw prompt -> token ids -> generation -> parsed text`
- `02_tool_calling_with_openrouter.ipynb`
  `tool call request -> host execution -> final answer`
- `03_memory_layer_comparison.ipynb`
  `without memory vs with memory`
- `04_mcp_stdio_demo.ipynb`
  `MCP discovery -> tools/list -> tools/call -> final answer`

실행 방법은 [`labs/README.md`](./labs/README.md)에 정리되어 있습니다.

## Files In This Directory

```text
week2/
├── README.md
├── AI_Agent_Structural_Engineering.pptx
├── ai_agent_mcps_reference.md
├── tool_calling_generation.md
├── week2_notion_learning_note.md
└── labs/
```

## Intended Outcome

Week 2의 목표는 특정 프레임워크 문법을 외우는 것이 아니라, 앞으로 어떤 agent SDK나 coding agent를 보더라도 아래 구조를 읽어낼 수 있게 만드는 것입니다.

- 모델이 무엇을 결정하는가
- runtime이 무엇을 실행하는가
- context가 어디서 누적되는가
- schema와 parsing이 왜 필요한가
- security boundary를 어디에 두어야 하는가
