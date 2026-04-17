# Week 4 Glossary: Level 2

> 상태: 작성 완료
> 범위: Week 4를 다 본 뒤 retrieval / graph / memory를 더 세밀하게 구분하기 위한 심화 용어

## 이 파일을 읽는 방법

각 항목은 아래 순서로 정리한다.

1. 한국어
2. 영어
3. 쉬운 정의
4. 실제 정의
5. 예시
6. 나온 위치
7. 어떤 맥락에서 나왔는지 / 왜 나왔는지

## 수록 용어

| 표제어 | 영어 | 왜 이 단계에 넣었는가 |
|---|---|---|
| 파라메트릭 / 비파라메트릭 메모리 | Parametric / Non-parametric memory | retrieval 기원을 더 정확히 이해하기 위해 필요 |
| 코사인 유사도 | Cosine similarity | embedding 비교의 대표 기준 |
| 벡터 인덱스 | Vector index | vector DB와 자주 섞여 보이는 개념 |
| Microsoft GraphRAG | Microsoft GraphRAG | corpus-level summary 계열 설명에 필요 |
| Neo4j GraphRAG | Neo4j GraphRAG | graph database 계열 설명에 필요 |
| 단기 / 장기 메모리 | Short-term / Long-term memory | memory 저장 범위를 구분하기 위해 필요 |
| 의미 / 경험 / 절차 메모리 | Semantic / Episodic / Procedural memory | memory 종류를 나눠 보기 위해 필요 |
| 파싱 / 구조화 | Parsing / Structuring | retrieval 이전 병목을 설명하기 위해 필요 |

## 상세

### 파라메트릭 / 비파라메트릭 메모리

- 한국어: 파라메트릭 메모리 / 비파라메트릭 메모리
- 영어: Parametric memory / Non-parametric memory
- 쉬운 정의: 모델 안에 배어 있는 기억과, 바깥에서 찾아오는 기억의 차이다.
- 실제 정의: parametric memory는 모델 가중치 안에 녹아 있는 지식이고, non-parametric memory는 외부 문서나 인덱스에서 retrieval로 가져오는 지식이다.
- 예시: 모델이 원래 알고 있던 상식은 parametric 쪽, 검색해서 붙인 최신 문서는 non-parametric 쪽이다.
- 나온 위치: `week4/week4_rag_memory_weekly_overview_notion.md`, `week4_ch01_why_retrieval.md`
- 맥락 / 왜 나왔는지: retrieval이 왜 필요한지 설명할 때 가장 핵심이 되는 대비다.

### 코사인 유사도

- 한국어: 코사인 유사도
- 영어: Cosine similarity
- 쉬운 정의: 두 벡터가 얼마나 같은 방향을 보는지 재는 점수다.
- 실제 정의: embedding vector 사이 각도의 코사인을 이용해 의미적 유사성을 측정하는 대표 지표다.
- 예시: 질문 벡터와 문서 벡터 방향이 비슷하면 점수가 높게 나온다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: semantic search가 어떻게 "비슷함"을 판단하는지 이해하려면 기본이 된다.

### 벡터 인덱스

- 한국어: 벡터 인덱스
- 영어: Vector index
- 쉬운 정의: 벡터를 더 빨리 찾게 해 주는 특수한 정리 구조다.
- 실제 정의: nearest-neighbor search를 빠르게 하기 위해 벡터 공간을 정리해 둔 자료구조다. vector database와 같은 말은 아니다.
- 예시: 임베딩 100만 개 중 가까운 것 몇 개를 빨리 찾도록 돕는 구조다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: 사람들이 vector DB와 vector index를 같은 것으로 보는 경우가 많아서 분리해 설명해야 한다.

### Microsoft GraphRAG

- 한국어: 마이크로소프트 그래프 RAG
- 영어: Microsoft GraphRAG
- 쉬운 정의: 문서 전체를 graph와 summary로 다시 짜서 넓은 질문에 답하려는 쪽이다.
- 실제 정의: 문서 코퍼스를 knowledge graph와 community summary 구조로 변환하고, Global / Local / DRIFT 같은 query mode로 retrieval을 수행하는 접근이다.
- 예시: 회사 전체 보고서 묶음에서 큰 흐름과 지역 세부를 함께 요약하는 질문에 강한 편이다.
- 나온 위치: `week4/chapter_notes/week4_ch05_microsoft_graphrag.md`
- 맥락 / 왜 나왔는지: 같은 GraphRAG라도 Microsoft 계열은 corpus-level summarization 색이 강하다는 점을 구분하려고 넣는다.

### Neo4j GraphRAG

- 한국어: 네오포제이 그래프 RAG
- 영어: Neo4j GraphRAG
- 쉬운 정의: graph database와 traversal을 활용해 관계를 직접 따라가는 쪽이다.
- 실제 정의: graph DB 위에서 vector, fulltext, traversal, query template, Text2Cypher 등을 조합해 relation-aware retrieval을 수행하는 접근이다.
- 예시: 사람, 팀, 프로젝트, 이벤트 관계를 따라가며 정확한 연결을 찾는 질문이 여기에 잘 맞는다.
- 나온 위치: `week4/chapter_notes/week4_ch06_neo4j_graphrag_text2cypher.md`
- 맥락 / 왜 나왔는지: Week 4는 Microsoft GraphRAG와 Neo4j GraphRAG를 같은 이름 아래 다른 계열로 나눠서 설명한다.

### 단기 / 장기 메모리

- 한국어: 단기 메모리 / 장기 메모리
- 영어: Short-term memory / Long-term memory
- 쉬운 정의: 잠깐만 쓰는 기억과 오래 남겨 두는 기억의 차이다.
- 실제 정의: short-term memory는 현재 세션이나 작업 흐름 중심의 기억이고, long-term memory는 사용자 선호나 반복 사실처럼 오래 재사용하는 기억이다.
- 예시: 방금 전 tool 결과는 short-term, 사용자의 꾸준한 톤 선호는 long-term 쪽에 가깝다.
- 나온 위치: `week4/chapter_notes/week4_ch08_memory_layer_policies.md`
- 맥락 / 왜 나왔는지: memory를 무조건 하나로 보면 무엇을 어디에 저장할지 정책을 세우기 어렵다.

### 의미 / 경험 / 절차 메모리

- 한국어: 의미 / 경험 / 절차 메모리
- 영어: Semantic / Episodic / Procedural memory
- 쉬운 정의: 사실 기억, 사건 기억, 방법 기억의 차이다.
- 실제 정의: semantic은 사실과 지식, episodic은 특정 상호작용 경험, procedural은 작업 방법과 규칙을 저장하는 메모리 분류다.
- 예시: "사용자는 서울에 산다"는 semantic, "지난주에 환불 문의를 했다"는 episodic, "답할 때 표로 정리한다"는 procedural 쪽에 가깝다.
- 나온 위치: `week4/chapter_notes/week4_ch08_memory_layer_policies.md`
- 맥락 / 왜 나왔는지: memory를 한 덩어리 저장소로 보지 않고 종류별로 나눠 봐야 write policy를 세우기 쉽다.

### 파싱 / 구조화

- 한국어: 파싱 / 구조화
- 영어: Parsing / Structuring
- 쉬운 정의: 원본 문서를 읽기 좋게 꺼내고 정리하는 단계다.
- 실제 정의: PDF, HWP, 표, 스캔 문서 같은 원본에서 텍스트와 메타데이터를 추출하고, retrieval 가능한 형태로 구조화하는 전처리 단계다.
- 예시: 보고서 PDF를 장 / 절 / 표 기준으로 나눠 저장하는 작업이다.
- 나온 위치: `week4/chapter_notes/week4_appendix_a_document_format_and_parsing.md`
- 맥락 / 왜 나왔는지: retrieval은 검색 단계부터 망가지는 것이 아니라, 그보다 앞단 문서 품질에서 이미 실패할 수 있기 때문이다.

## 출처

- [week4_rag_memory_weekly_overview_notion.md](../../week4/week4_rag_memory_weekly_overview_notion.md)
- [prerequisite_database_and_embedding_basics_for_rag.md](../../week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md)
- [week4_ch05_microsoft_graphrag.md](../../week4/chapter_notes/week4_ch05_microsoft_graphrag.md)
- [week4_ch06_neo4j_graphrag_text2cypher.md](../../week4/chapter_notes/week4_ch06_neo4j_graphrag_text2cypher.md)
- [week4_ch08_memory_layer_policies.md](../../week4/chapter_notes/week4_ch08_memory_layer_policies.md)
- [week4_appendix_a_document_format_and_parsing.md](../../week4/chapter_notes/week4_appendix_a_document_format_and_parsing.md)
