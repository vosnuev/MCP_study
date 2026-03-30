# SKN 28기 AI Agent Study

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
![Status](https://img.shields.io/badge/status-active-2ea44f)
![Current Week](https://img.shields.io/badge/week-2-blue)
![Labs](https://img.shields.io/badge/labs-jupyter%20%2B%20uv-6f42c1)

SKN 28기 AI Agent 스터디를 위한 공개 자료 저장소입니다.

이 리포에는 각 주차별로 다음 자료들을 순차적으로 정리해 둘 예정입니다.

- 원본 학습 자료와 슬라이드
- 노션용 정리 문서와 보조 Markdown
- 참고 링크, 영상, 레퍼런스 큐레이션
- Jupyter 기반 실습 노트북과 최소 실행 환경

현재는 `week2` 자료가 정리되어 있으며, 이후 주차 자료도 같은 구조로 확장할 예정입니다.

## Repository Layout

```text
.
├── README.md
├── LICENSE
└── week2
    ├── AI_Agent_Structural_Engineering.pptx
    ├── ai_agent_mcps_reference.md
    ├── tool_calling_generation.md
    ├── week2_notion_learning_note.md
    └── labs
        ├── README.md
        ├── pyproject.toml
        ├── lab_utils.py
        ├── uv.lock
        └── notebooks
```

## What This Repository Covers

이 스터디는 단순한 "에이전트 사용법"보다 아래 구조를 이해하는 데 초점을 둡니다.

- LLM의 기본 mental model
- tool use와 host runtime의 역할 분리
- memory / context replay의 의미
- MCP의 discovery, schema, execution 구조
- skill, config, trust boundary, approval layer

## Current Content

### Week 2

주제: `LLM / Tool Use / MCP / Skill의 구조 이해`

포함 자료:

- [`week2/week2_notion_learning_note.md`](./week2/week2_notion_learning_note.md)
  수업 진행을 위한 메인 노트입니다. LLM mental model, tool calling evolution, MCP, skill, security, trust boundary까지 한 흐름으로 정리해 두었습니다.
- [`week2/ai_agent_mcps_reference.md`](./week2/ai_agent_mcps_reference.md)
  MCP 관련 영상과 참고 자료를 수업 목적에 맞게 재분류한 큐레이션 문서입니다.
- [`week2/tool_calling_generation.md`](./week2/tool_calling_generation.md)
  tool calling 발전 흐름과 시퀀스 다이어그램 정리에 사용하는 보조 문서입니다.
- [`week2/AI_Agent_Structural_Engineering.pptx`](./week2/AI_Agent_Structural_Engineering.pptx)
  발표/강의용 프레젠테이션 파일입니다.
- [`week2/labs`](./week2/labs)
  수업 중 직접 실행해 볼 수 있는 Jupyter 실습 프로젝트입니다.

### Week 2 Labs

실습 노트북은 아래 네 축으로 구성되어 있습니다.

1. `chat template -> raw prompt -> token ids -> parsed text`
2. `tool call request -> host execution -> final answer`
3. `without memory vs with memory`
4. `MCP discovery -> tools/list -> tools/call -> final answer`

자세한 실행 방법은 [`week2/labs/README.md`](./week2/labs/README.md)를 참고하면 됩니다.

## Quick Start

```bash
uv sync --project week2/labs
cp week2/labs/.env.example week2/labs/.env
uv run --project week2/labs jupyter lab
```

기본 실행 기준은 `week2/labs/notebooks/` 아래 노트북을 순서대로 보는 방식입니다.

## Update Policy

이 리포에는 주차별로 아래 종류의 자료가 계속 추가될 예정입니다.

- 원본 스터디 자료
- 노션 정리용 Markdown
- 보조 다이어그램 및 레퍼런스 링크
- 실습 노트북

즉, "수업에서 보는 자료"와 "직접 실행해 보는 자료"를 한 저장소 안에서 같이 관리하는 구조를 목표로 합니다.

## License

이 저장소는 [MIT License](./LICENSE)를 따릅니다.
