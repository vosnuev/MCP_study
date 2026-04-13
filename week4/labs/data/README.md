# Week 4 Shared Data

Week 4 실습 데이터는 두 층으로 나뉩니다.

## Lab 1 전용

- `lab1_mini_corpus.json`
  표현 방식 비교용 한국어 mini corpus입니다. sparse / Word2Vec / BERT가 서로 다르게 반응해야 하는 문장쌍을 넣었습니다.

## Lab 2 전용

- `public_report_demo.json`
  Lab 2용 online long-form report 메타데이터와 query 세트입니다. 실제 본문은 notebook에서 SEC HTML source를 live fetch합니다.

## Lab 3~5 공용

- `asteria_corpus.json`
  `Asteria Corp` fictional enterprise corpus입니다. 정책, incident, project, meeting, system, customer tier 문서를 함께 담고 있습니다.
- `agentic_rag_cases.json`
  Lab 3에서 vanilla one-shot과 agentic loop를 비교할 질문 세트입니다.
- `memory_dialogues.json`
  현재 notebook main flow에는 직접 쓰지 않지만, memory 관련 변형 실습이나 후속 확장용 starter set입니다.
- `graph_seed_triples.json`
  Lab 4 ontology / graph insertion용 seed node, edge, provenance 정보입니다.
- `document_ops_demo.json`
  Lab 5 강사 demo용 bad document / good document / eval query 세트입니다.

## 데이터 사용 원칙

- Lab 1은 표현, retrieval, rerank를 작은 corpus에서 함께 보여주는 데 집중합니다.
- Lab 2는 실제 온라인 보고서를 가져와서 chunking과 vanilla RAG를 보여줍니다.
- Lab 3~5는 같은 Asteria 도메인을 공유해서 agentic RAG / graph / ops가 하나의 맥락으로 이어지도록 설계했습니다.
- 현재 데이터는 notebook skeleton이 즉시 돌아가도록 만든 starter set입니다. 실제 수업에서는 corpus를 더 늘려도 파일 포맷은 그대로 유지하는 것을 권장합니다.
