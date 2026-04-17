# SKN 28기 AI Agent Study

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
![Status](https://img.shields.io/badge/status-active-2ea44f)
![Current Week](https://img.shields.io/badge/week-4-blue)
![Labs](https://img.shields.io/badge/labs-jupyter%20%2B%20uv-6f42c1)

SKN 28기 AI Agent 스터디를 위한 공개 자료 저장소입니다.

이 리포에는 각 주차별로 다음 자료들을 순차적으로 정리해 둘 예정입니다.

- 원본 학습 자료와 슬라이드
- 노션용 정리 문서와 보조 Markdown
- 참고 링크, 영상, 레퍼런스 큐레이션
- Jupyter 기반 실습 노트북과 최소 실행 환경

현재는 `week2`, `week3`, `week4` 자료가 정리되어 있으며, 이후 주차 자료도 같은 구조로 확장할 예정입니다.

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── glossary
│   ├── README.md
│   ├── _templates
│   ├── week2
│   │   ├── level0.md
│   │   ├── level1.md
│   │   └── level2.md
│   ├── week3
│   │   ├── level0.md
│   │   ├── level1.md
│   │   └── level2.md
│   └── week4
│       ├── level0.md
│       ├── level1.md
│       └── level2.md
├── week2
│   ├── AI_Agent_Structural_Engineering.pptx
│   ├── ai_agent_mcps_reference.md
│   ├── tool_calling_generation.md
│   ├── week2_notion_learning_note.md
│   └── labs
│       ├── README.md
│       ├── pyproject.toml
│       ├── lab_utils.py
│       ├── uv.lock
│       └── notebooks
├── week3
│   ├── Prompt_System_Architecture.pptx
│   ├── chapter_notes
│   ├── slide_generation
│   ├── reference_pdf
│   ├── week3_notion_study_note.md
│   └── labs
│       ├── README.md
│       ├── pyproject.toml
│       ├── lab_utils.py
│       ├── uv.lock
│       └── notebooks
└── week4
    ├── The_Context_Blueprint.pptx
    ├── chapter_notes
    ├── slide_generation
    ├── week4_rag_memory_weekly_overview_notion.md
    └── labs
        ├── README.md
        ├── pyproject.toml
        ├── lab_utils.py
        ├── uv.lock
        ├── data
        └── notebooks
```

## What This Repository Covers

이 스터디는 단순한 "에이전트 사용법"보다 아래 구조를 이해하는 데 초점을 둡니다.

- LLM의 기본 mental model
- tool use와 host runtime의 역할 분리
- memory / context replay의 의미
- MCP의 discovery, schema, execution 구조
- skill, config, trust boundary, approval layer

## Glossary

이 저장소의 단어장은 이제 `주차별 -> 단계별` 구조로 관리합니다.

- 상위 안내: [`glossary/README.md`](./glossary/README.md)
- 주차별 파일: [`week2`](./glossary/week2/level0.md), [`week3`](./glossary/week3/level0.md), [`week4`](./glossary/week4/level0.md)
- 공통 템플릿: [`week_glossary_template.md`](./glossary/_templates/week_glossary_template.md), [`level_glossary_template.md`](./glossary/_templates/level_glossary_template.md), [`term_entry_template.md`](./glossary/_templates/term_entry_template.md)

읽는 기본 순서는 `glossary/README.md -> weekN/level0.md -> weekN/level1.md -> weekN/level2.md`입니다.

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

### Week 3

주제: `Prompt Engineering / Prompt Structure / Templating / Caching / Prompting History / Prompt Evaluation`

포함 자료:

- [`week3/week3_notion_study_note.md`](./week3/week3_notion_study_note.md)
  주차 전체를 아우르는 참고용 스터디 노트입니다. Prompt engineering의 큰 흐름과 참고 자료를 한 파일에 모아 둔 문서입니다.
- [`week3/chapter_notes`](./week3/chapter_notes)
  실제 수업 진행과 복습이 쉽도록 Chapter 1~6을 분리해 정리한 메인 학습 노트입니다.
- [`week3/slide_generation`](./week3/slide_generation)
  수업용 슬라이드 생성에 쓰는 프롬프트와 원본 소스 문서를 모아 둔 디렉토리입니다.
- [`week3/reference_pdf`](./week3/reference_pdf)
  Artificial Analysis 리포트와 비용 관련 참고 PDF를 모아 둔 디렉토리입니다.
- [`week3/Prompt_System_Architecture.pptx`](./week3/Prompt_System_Architecture.pptx)
  Week 3 발표/강의용 프레젠테이션 파일입니다.
- [`week3/labs`](./week3/labs)
  prompt A/B 비교와 Jinja2 templating을 직접 실행해 볼 수 있는 Jupyter 실습 프로젝트입니다.

### Week 3 Chapters

Week 3의 챕터 노트는 아래 흐름으로 구성되어 있습니다.

1. 좋은 prompt / 나쁜 prompt 비교
2. Prompt의 구조와 종류
3. Prompt templating
4. Prompt caching
5. Prompting의 역사
6. 논문은 어떻게 좋은 prompt를 판단했는가

자세한 목차는 [`week3/chapter_notes/README.md`](./week3/chapter_notes/README.md)를 참고하면 됩니다.

### Week 3 Labs

실습 노트북은 아래 두 축으로 구성되어 있습니다.

1. `같은 user request + 같은 model + 같은 tool` 조건에서 internal prompt만 바꿨을 때 결과가 어떻게 달라지는지 비교
2. inline string과 Jinja2 템플릿을 비교하면서 prompt asset을 어떻게 재사용 가능한 구조로 만들 수 있는지 확인

자세한 실행 방법은 [`week3/labs/README.md`](./week3/labs/README.md)를 참고하면 됩니다.

### Week 4

주제: `RAG / Agentic RAG / GraphRAG / Memory as Context Reinjection`

포함 자료:

- [`week4/week4_rag_memory_weekly_overview_notion.md`](./week4/week4_rag_memory_weekly_overview_notion.md)
  week4 전체를 한 번에 훑는 메인 안내 문서입니다. 왜 retrieval이 필요해졌는지, memory를 어떤 관점에서 봐야 하는지, GraphRAG가 어디에 들어오는지를 한 흐름으로 정리했습니다.
- [`week4/chapter_notes`](./week4/chapter_notes)
  prerequisite, overview, chapter 1~8, appendix까지 학생용 읽기 자료로 정리한 메인 노트입니다.
- [`week4/slide_generation`](./week4/slide_generation)
  week4 슬라이드 설계안, notion용 재구성 문서, slide blueprint를 모아 둔 디렉토리입니다.
- [`week4/The_Context_Blueprint.pptx`](./week4/The_Context_Blueprint.pptx)
  week4 발표/강의용 프레젠테이션 파일입니다.
- [`week4/labs`](./week4/labs)
  representation 비교, vanilla RAG, agentic RAG, Neo4j GraphRAG를 직접 실행해 볼 수 있는 Jupyter 실습 프로젝트입니다.

### Week 4 Chapters

Week 4의 챕터 노트는 아래 흐름으로 구성되어 있습니다.

1. retrieval이 왜 필요해졌는가
2. vanilla RAG baseline
3. long context와 RAG failure
4. agentic RAG로의 진화
5. Microsoft GraphRAG
6. Neo4j GraphRAG와 Text2Cypher
7. database/graph/vector 관점에서 보는 retrieval
8. memory layer와 write policy

자세한 목차는 [`week4/chapter_notes/README.md`](./week4/chapter_notes/README.md)를 참고하면 됩니다.

### Week 4 Labs

실습 노트북은 아래 네 축으로 구성되어 있습니다.

1. `representation이 바뀌면 retrieval 결과가 어떻게 달라지는가`
2. `real report를 chunking해서 vanilla RAG를 만들면 어떤 한계가 보이는가`
3. `one-shot retrieval과 agentic retrieval loop는 무엇이 다른가`
4. `relation-heavy question에서 graph traversal이 왜 유리한가`

자세한 실행 방법은 [`week4/labs/README.md`](./week4/labs/README.md)를 참고하면 됩니다.

## Quick Start

```bash
uv sync --project week2/labs
cp week2/labs/.env.example week2/labs/.env
uv run --project week2/labs jupyter lab
```

Week 3 실습을 실행하려면 아래를 사용하면 됩니다.

```bash
uv sync --project week3/labs
cp week3/labs/.env.example week3/labs/.env
uv run --project week3/labs jupyter lab
```

Week 4 실습을 실행하려면 아래를 사용하면 됩니다.

```bash
uv sync --project week4/labs
cp week4/labs/.env.example week4/labs/.env
uv run --project week4/labs jupyter lab
```

기본 실행 기준은 각 주차의 `labs/notebooks/` 아래 노트북을 순서대로 보는 방식입니다.

## Update Policy

이 리포에는 주차별로 아래 종류의 자료가 계속 추가될 예정입니다.

- 원본 스터디 자료
- 노션 정리용 Markdown
- 보조 다이어그램 및 레퍼런스 링크
- 실습 노트북

즉, "수업에서 보는 자료"와 "직접 실행해 보는 자료"를 한 저장소 안에서 같이 관리하는 구조를 목표로 합니다.

## License

이 저장소는 [MIT License](./LICENSE)를 따릅니다.
