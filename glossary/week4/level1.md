# Week 4 Glossary: Level 1

> 상태: 작성 완료
> 범위: Week 4 챕터 흐름을 따라가려면 바로 알아야 하는 핵심 구조 용어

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
| REALM | REALM | retrieval의 기원 설명에 필요 |
| 바닐라 RAG | Vanilla RAG | 모든 확장 구조의 baseline |
| 재순위화 | Reranking | retrieval 품질 보정 핵심 |
| 상위 k개 선택 | Top-k | retrieval 설계에서 자주 나오는 결정 |
| 긴 문맥 | Long context | RAG와 자주 비교되는 개념 |
| 에이전틱 RAG | Agentic RAG | Week 4 후반부 핵심 |
| GraphRAG | GraphRAG | Microsoft / Neo4j 두 갈래 설명의 공통 이름 |
| Text2Cypher | Text2Cypher | Neo4j 파트 핵심 용어 |
| 쓰기 정책 | Write policy | memory를 설명할 때 가장 중요한 운영 개념 |

## 상세

### REALM

- 한국어: 리얼름
- 영어: REALM
- 쉬운 정의: 외부 지식을 같이 찾아 보게 하자는 초기 retrieval 연구 이름이다.
- 실제 정의: parametric memory만으로는 부족한 지식 접근 문제를 retrieval로 보완하려 한 대표 초기 연구다.
- 예시: 모델이 학습된 기억만 쓰지 말고 문서를 같이 찾아보게 하는 아이디어다.
- 나온 위치: `week4/chapter_notes/week4_ch01_why_retrieval.md`
- 맥락 / 왜 나왔는지: Week 4가 retrieval의 문제의식과 기원을 설명할 때 가장 먼저 참조하는 축이다.

### 바닐라 RAG

- 한국어: 바닐라 RAG
- 영어: Vanilla RAG
- 쉬운 정의: 가장 기본형 RAG다.
- 실제 정의: 문서 수집 -> chunking -> embedding -> indexing -> retrieve -> augment -> generate 순서로 동작하는 baseline 파이프라인이다.
- 예시: 질문이 들어오면 한 번 검색하고, 그 결과를 붙여 한 번 답하는 구조다.
- 나온 위치: `week4/chapter_notes/week4_ch02_vanilla_rag_baseline.md`
- 맥락 / 왜 나왔는지: 최신 이름들을 이해하려면 먼저 baseline을 정확히 알아야 하기 때문이다.

### 재순위화

- 한국어: 재순위화
- 영어: Reranking
- 쉬운 정의: 처음 찾은 결과를 다시 한 번 더 좋은 순서로 정렬하는 것이다.
- 실제 정의: 초기 retrieval 결과를 더 강한 판단 기준으로 다시 평가해 relevance 순서를 조정하는 단계다.
- 예시: 처음엔 비슷한 문단 10개를 뽑고, 그중에서 정말 질문과 맞는 순서로 다시 줄 세우는 것이다.
- 나온 위치: `week4/chapter_notes/week4_ch02_vanilla_rag_baseline.md`
- 맥락 / 왜 나왔는지: retrieve 한 번으로는 noisy result가 섞이기 쉬워서 품질 보정 단계가 필요하다.

### 상위 k개 선택

- 한국어: 상위 k개 선택
- 영어: Top-k
- 쉬운 정의: 검색 결과 중 앞에서 몇 개만 쓸지 정하는 것이다.
- 실제 정의: retrieval 결과를 고정 개수만큼 잘라 context에 넣는 운영 결정이다.
- 예시: 상위 5개 문단만 프롬프트에 붙이는 식이다.
- 나온 위치: `week4/chapter_notes/week4_ch03_rag_failures_long_context.md`
- 맥락 / 왜 나왔는지: 너무 적게 넣으면 놓치고, 너무 많이 넣으면 노이즈가 늘어나는 trade-off가 생긴다.

### 긴 문맥

- 한국어: 긴 문맥
- 영어: Long context
- 쉬운 정의: 모델이 한 번에 훨씬 더 많은 입력을 볼 수 있는 능력이다.
- 실제 정의: larger context window를 통해 더 많은 토큰을 한 번에 처리하는 특성이다. 하지만 relevance selection 문제를 자동으로 해결하지는 않는다.
- 예시: 책 몇 장 분량을 한 번에 넣을 수 있어도, 꼭 필요한 부분을 잘 고르는 문제는 남아 있다.
- 나온 위치: `week4/chapter_notes/week4_ch03_rag_failures_long_context.md`
- 맥락 / 왜 나왔는지: "long context면 RAG가 필요 없다"는 오해를 바로잡기 위해 중요하다.

### 에이전틱 RAG

- 한국어: 에이전틱 RAG
- 영어: Agentic RAG
- 쉬운 정의: 한 번만 검색하고 끝내지 않고, 필요하면 다시 찾고 다시 읽는 RAG다.
- 실제 정의: retrieval을 고정 파이프라인이 아니라 agent loop 안의 행동으로 보고, search / open / re-search를 반복하는 구조다.
- 예시: 첫 검색이 애매하면 다른 키워드로 다시 찾고, 더 좋은 문서를 열어 보는 식이다.
- 나온 위치: `week4/chapter_notes/week4_ch04_agentic_rag_evolution.md`, `week4/labs/README.md`
- 맥락 / 왜 나왔는지: static retrieval이 실패할 때 어떻게 보정하는지가 Week 4 후반부 핵심 주제이기 때문이다.

### GraphRAG

- 한국어: 그래프 RAG
- 영어: GraphRAG
- 쉬운 정의: 관계 구조를 더 잘 살리려고 graph를 함께 쓰는 retrieval 접근이다.
- 실제 정의: knowledge graph, graph database, traversal, community summary 등을 활용해 relation-aware retrieval을 강화하는 여러 계열의 접근을 가리킨다.
- 예시: 회사, 팀, 프로젝트 관계를 따라가며 답을 만드는 질의가 여기에 가깝다.
- 나온 위치: `week4/week4_rag_memory_weekly_overview_notion.md`
- 맥락 / 왜 나왔는지: Week 4는 같은 GraphRAG라는 말을 Microsoft 계열과 Neo4j 계열로 나눠서 설명한다.

### Text2Cypher

- 한국어: 텍스트 투 사이퍼
- 영어: Text2Cypher
- 쉬운 정의: 자연어 질문을 그래프 질의문으로 바꾸는 방식이다.
- 실제 정의: 사용자의 질문을 Cypher query로 변환해 graph database에서 직접 relation query를 수행하는 workflow다.
- 예시: "A 회사와 B 프로젝트를 동시에 맡은 팀은?" 같은 질문을 Cypher로 바꾸는 것이다.
- 나온 위치: `week4/chapter_notes/week4_ch06_neo4j_graphrag_text2cypher.md`
- 맥락 / 왜 나왔는지: Neo4j GraphRAG 파트에서 relation-heavy query를 푸는 대표 방법으로 등장한다.

### 쓰기 정책

- 한국어: 쓰기 정책
- 영어: Write policy
- 쉬운 정의: 어떤 정보를 언제 기억으로 저장할지 정하는 규칙이다.
- 실제 정의: memory layer에서 어떤 정보를 session에만 둘지, long-term으로 올릴지, 아예 버릴지를 결정하는 운영 정책이다.
- 예시: 사용자의 일회성 농담은 저장하지 않고, 장기 선호만 저장하는 식이다.
- 나온 위치: `week4/chapter_notes/week4_ch08_memory_layer_policies.md`
- 맥락 / 왜 나왔는지: Week 4는 memory를 저장소보다 "기록 정책" 문제로 설명한다.

## 출처

- [week4_ch01_why_retrieval.md](../../week4/chapter_notes/week4_ch01_why_retrieval.md)
- [week4_ch02_vanilla_rag_baseline.md](../../week4/chapter_notes/week4_ch02_vanilla_rag_baseline.md)
- [week4_ch03_rag_failures_long_context.md](../../week4/chapter_notes/week4_ch03_rag_failures_long_context.md)
- [week4_ch04_agentic_rag_evolution.md](../../week4/chapter_notes/week4_ch04_agentic_rag_evolution.md)
- [week4_ch06_neo4j_graphrag_text2cypher.md](../../week4/chapter_notes/week4_ch06_neo4j_graphrag_text2cypher.md)
- [week4_ch08_memory_layer_policies.md](../../week4/chapter_notes/week4_ch08_memory_layer_policies.md)
