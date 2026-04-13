# Ch5. GraphRAG I: Microsoft GraphRAG

## 한 줄 핵심

Microsoft GraphRAG는 graph DB 제품 설명이라기보다, **문서 코퍼스를 knowledge graph와 community summary로 구조화해 corpus-level retrieval을 개선하려는 접근**이다.

## 0. 이 챕터를 왜 보는가

- “GraphRAG”라는 단어가 vendor마다 다르게 쓰이기 때문에 먼저 Microsoft framing을 독립된 family로 분리해야 한다.
- 이 챕터를 Neo4j 챕터와 합쳐 버리면 같은 이름을 같은 개념으로 오해하기 쉽다.

## 1. 핵심 메시지

- Microsoft GraphRAG는 raw chunk retrieval만으로 어려운 global question을 다루려는 시도다.
- 핵심 자산은 graph 그 자체보다, graph 위에서 만들어지는 community hierarchy와 summary다.
- query mode를 Global / Local / DRIFT / Basic으로 나눠 설명해야 혼동이 줄어든다.

## 2. 먼저 잡고 들어갈 문제의식

plain chunk retrieval은 특정 문단을 찾는 데는 유리하지만, 문서 코퍼스 전체를 요약하거나 큰 흐름을 묻는 질문에는 약하다.

예를 들어:

- “이 회사의 반복되는 incident 패턴은 무엇인가?”
- “코퍼스 전반에서 가장 많이 등장하는 위험 요인은 무엇인가?”
- “여러 팀 문서를 합쳤을 때 전체 전략 방향은 무엇인가?”

이런 질문은 한두 개 chunk를 top-k로 가져오는 방식만으로는 답하기 어렵다. Microsoft GraphRAG는 이런 corpus-level question을 해결하려고 한다.

## 3. 핵심 source

### Source A. Microsoft GraphRAG docs

- 링크: [https://microsoft.github.io/graphrag/](https://microsoft.github.io/graphrag/)
- source type: official docs
- 문서 전체 흐름은 document corpus에서 entity/relation을 뽑고, graph와 community hierarchy를 만든 뒤, query mode에 따라 이를 활용하는 것이다.
- 읽을 때 붙잡을 문장:
  - “이건 graph DB 튜토리얼이라기보다, corpus structuring pipeline 설명에 가깝다.”

### Source B. From Local to Global: A Graph RAG Approach to Query-Focused Summarization

- 링크: [arXiv 2404.16130](https://arxiv.org/abs/2404.16130)
- source type: paper
- 핵심 메시지는 local evidence retrieval만으로는 global question에 취약하므로, hierarchical community summary가 필요하다는 것이다.
- 논문 제목 자체가 local-to-global framing을 정확히 보여준다.

### Source C. Query Overview

- 링크: [Query Overview](https://microsoft.github.io/graphrag/query/overview/)
- source type: official docs
- Global / Local / DRIFT / Basic query를 구분해 설명한다.
- 이 네 모드는 “무엇을 묻느냐에 따라 retrieval view가 달라진다”는 메시지로 읽으면 된다.

## 4. 구조 설명

```mermaid
flowchart TD
    A["Document Corpus"] --> B["Entity / Relation Extraction"]
    B --> C["Knowledge Graph"]
    C --> D["Community Detection"]
    D --> E["Hierarchical Communities"]
    E --> F["Community Summaries"]
    F --> G["Global / Local / DRIFT / Basic Query Modes"]
```

### Microsoft GraphRAG의 기본 흐름

1. 문서 코퍼스를 준비한다.
2. entity와 relation을 추출한다.
3. graph를 구성한다.
4. community detection과 hierarchy를 만든다.
5. community별 summary를 생성한다.
6. 질문 유형에 따라 local 또는 global query mode를 사용한다.

### Query mode 감각

```mermaid
flowchart LR
    A["Basic"] --> A1["Baseline Retrieval"]
    B["Local"] --> B1["Entity Neighborhood"]
    C["Global"] --> C1["Corpus-level Summary"]
    D["DRIFT"] --> D1["Exploratory Follow-up Search"]
```

- Basic: 일반적인 baseline retrieval
- Local: 특정 entity neighborhood 중심 질의
- Global: community summary 기반의 corpus-level 질의
- DRIFT: 대화형 탐색이나 follow-up 탐색에 가까운 모드

여기서 중요한 것은 “GraphRAG = graph DB 질의”가 아니라, graph를 이용해 corpus를 더 계층적으로 조직하고 summary를 retrieval 자산으로 만든다는 점이다.

## 5. 한계와 반론

- graph extraction 품질이 낮으면 downstream summary도 흔들린다.
- community summary는 비용이 크고, corpus update 시 유지 관리가 필요하다.
- relation-heavy transactional query에는 별도 graph DB 질의가 더 적합할 수 있다.

즉 Microsoft GraphRAG는 모든 graph use case의 일반식이 아니라, **document corpus summarization에 특화된 framing**으로 이해해야 한다.

## 6. 생각해볼 예시

- local question과 global question을 나란히 놓고 비교해 보면, 왜 chunk top-k만으로 global question이 어려운지 더 잘 보인다.
- community summary 기반 map-reduce 느낌의 그림을 한 장 직접 그려 보면 구조가 빨리 잡힌다.
- “코퍼스를 구조화해서 큰 그림 질문에 답한다”는 문장을 계속 붙잡고 읽으면 이 챕터의 초점을 잃지 않게 된다.

## 7. 읽고 나서 스스로 설명해보기

- Microsoft GraphRAG는 graph DB 세일즈가 아니라, 문서 코퍼스를 더 구조화해서 retrieval을 개선하려는 접근이다.
- 핵심은 edge 하나하나보다, community hierarchy와 community summary다.
- global question과 local question을 같은 retrieval 모드로 처리하지 않겠다는 점이 이 접근의 출발점이다.
- 이 챕터는 graph traversal보다 corpus organization에 방점이 찍혀 있다.

## 8. 꼭 기억할 한 줄

> Microsoft GraphRAG는 graph를 이용해  
> **문서 코퍼스를 local retrieval에서 global summarization으로 확장하는 접근**이다.

## 9. 참고 링크

- Microsoft GraphRAG docs: [https://microsoft.github.io/graphrag/](https://microsoft.github.io/graphrag/)
- GraphRAG paper: [https://arxiv.org/abs/2404.16130](https://arxiv.org/abs/2404.16130)
- Query Overview: [https://microsoft.github.io/graphrag/query/overview/](https://microsoft.github.io/graphrag/query/overview/)
