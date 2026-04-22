# AI Agent Study Glossary

> 상태: 주차별 / 단계별 구조로 정리 완료
> 목적: 각 주차에서 막히는 용어를 `level0 -> level1 -> level2` 순서로 다시 볼 수 있게 정리

## 구조

```text
glossary
├── README.md
├── _templates
│   ├── level_glossary_template.md
│   ├── term_entry_template.md
│   └── week_glossary_template.md
├── week2
│   ├── level0.md
│   ├── level1.md
│   └── level2.md
├── week3
│   ├── level0.md
│   ├── level1.md
│   └── level2.md
├── week4
│   ├── level0.md
│   ├── level1.md
│   └── level2.md
└── week5
    ├── level0.md
    ├── level1.md
    └── level2.md
```

## 읽는 순서

1. 먼저 이 [README.md](./README.md)에서 구조와 규칙을 본다.
2. 그다음 원하는 주차 폴더로 들어간다.
3. 항상 `level0.md`부터 읽는다.
4. 이해가 되면 `level1.md`로 올라간다.
5. 마지막으로 `level2.md`에서 심화 용어를 본다.

## 작성 원칙

- 처음 보는 사람이 바로 막히는 단어를 먼저 넣는다.
- 같은 주차 안에서 자주 같이 나오는 용어끼리 묶는다.
- 너무 비슷한 용어는 한 표제어로 합쳐서 설명한다.
- 아직 수업에서 깊게 안 다룬 것은 2단계나 다음 주차로 미룬다.
- 한 주차 glossary만 읽어도 그 주차 수업을 따라갈 수 있게 중복을 허용한다.

## 템플릿

- [week_glossary_template.md](./_templates/week_glossary_template.md)
  새 주차 glossary를 만들 때 어떤 주제와 질문으로 시작할지 정리하는 템플릿
- [level_glossary_template.md](./_templates/level_glossary_template.md)
  `level0.md`, `level1.md`, `level2.md` 공통 템플릿
- [term_entry_template.md](./_templates/term_entry_template.md)
  개별 용어를 같은 형식으로 쓰기 위한 상세 항목 템플릿

## 새 주차 추가 방법

1. `glossary/weekN/` 디렉토리를 만든다.
2. 그 안에 `level0.md`, `level1.md`, `level2.md`를 만든다.
3. 각 파일은 [level_glossary_template.md](./_templates/level_glossary_template.md) 형식을 따른다.
4. 개별 용어는 [term_entry_template.md](./_templates/term_entry_template.md) 항목 순서를 그대로 따른다.
5. 이 README의 주차별 링크에도 새 주차를 추가한다.

## 주차별 링크

- Week 2
  LLM, tool use, MCP, skill, trust boundary를 보는 주차
  [level0](./week2/level0.md) / [level1](./week2/level1.md) / [level2](./week2/level2.md)
- Week 3
  prompt engineering, templating, caching, eval을 보는 주차
  [level0](./week3/level0.md) / [level1](./week3/level1.md) / [level2](./week3/level2.md)
- Week 4
  retrieval, RAG, GraphRAG, memory layer를 보는 주차
  [level0](./week4/level0.md) / [level1](./week4/level1.md) / [level2](./week4/level2.md)
- Week 5
  다음 주차 주제가 정해지면 같은 구조로 이어서 정리하는 자리
  [level0](./week5/level0.md) / [level1](./week5/level1.md) / [level2](./week5/level2.md)

## 메모

- `week2`, `week3`는 기존 통합 glossary를 주차별로 다시 나눈 버전이다.
- `week4`는 이번 리팩토링에서 처음 추가한 초안이다.
- `week5`는 같은 구조로 먼저 스캐폴드를 만들어 둔 상태다.
- 이후 `week6` 이상도 같은 flat 구조를 그대로 따르면 된다.
