# Week 4 Shared Data

Week 4 실습 데이터는 두 층으로 나뉩니다.

## Lab 1 전용

- `lab1_mini_corpus.json`
  표현 방식 비교용 한국어 mini corpus입니다. sparse / Word2Vec / BERT가 서로 다르게 반응해야 하는 문장쌍을 넣었습니다.

## Lab 2~5 공용

- `asteria_corpus.json`
  `Asteria Corp` fictional enterprise corpus입니다. 정책, incident, project, meeting, system, customer tier 문서를 함께 담고 있습니다.
- `lab2_gold_queries.json`
  Lab 2 benchmark용 query와 gold chunk annotation입니다.
- `memory_dialogues.json`
  Lab 3 memory comparison용 대화 로그와 selective memory object입니다.
- `graph_seed_triples.json`
  Lab 4 ontology / graph insertion용 seed node, edge, provenance 정보입니다.
- `document_ops_demo.json`
  Lab 5 강사 demo용 bad document / good document / eval query 세트입니다.

## 데이터 사용 원칙

- Lab 1~2는 표현과 retrieval 차이를 보여주는 데 집중합니다.
- Lab 3~5는 같은 도메인을 공유해서, memory / RAG / graph / ops가 하나의 맥락으로 이어지도록 설계했습니다.
- 현재 데이터는 notebook skeleton이 즉시 돌아가도록 만든 starter set입니다. 실제 수업에서는 corpus를 더 늘려도 파일 포맷은 그대로 유지하는 것을 권장합니다.
