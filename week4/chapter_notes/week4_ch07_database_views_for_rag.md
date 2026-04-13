# Ch7. 데이터베이스 관점: SQL / NoSQL / Vector / Graph

## 한 줄 핵심

RAG는 모델 기술이기도 하지만, 동시에 **데이터를 어떤 구조로 저장하고 어떤 질의로 꺼낼 것인가**의 문제다.

## 0. 이 챕터를 왜 보는가

- Week 4는 DB 강의가 아니지만, retrieval을 이해하려면 저장 구조를 아주 약하게라도 구분할 필요가 있다.
- “vector DB를 쓰면 다 해결된다” 같은 오해를 줄이는 역할을 한다.
- Lab 4와 Lab 5에서 문서 구조, metadata, graph retrieval을 설명할 때 기준점이 된다.

## 1. 핵심 메시지

- SQL, document, vector, graph는 서로 다른 query pattern에 최적화된 구조다.
- vector DB는 semantic similarity에 강하고, graph DB는 relation traversal에 강하다.
- 어떤 경우에는 PostgreSQL + JSONB + 적절한 index만으로도 충분하다.

## 2. 먼저 잡고 들어갈 문제의식

실무에서 retrieval 시스템을 설계할 때 먼저 물어야 하는 질문은 “무슨 DB가 유행하는가?”가 아니다.

- 데이터는 row/column 구조인가?
- 문서 자체가 핵심 자산인가?
- 의미 유사도가 핵심인가?
- 관계 체인을 추적해야 하는가?
- metadata filter와 transactional consistency가 중요한가?

이 질문에 따라 저장소 선택이 달라진다.

## 3. 핵심 source

### Source A. PostgreSQL JSON / JSONB Docs

- 링크: [https://www.postgresql.org/docs/current/datatype-json.html](https://www.postgresql.org/docs/current/datatype-json.html)
- source type: official docs
- Postgres 안에서도 semi-structured data를 다룰 수 있다는 점을 보여준다.
- 읽을 때 붙잡을 문장:
  - “RAG라고 해서 무조건 별도 document DB가 필요한 건 아니다.”
  - “metadata 중심 workload라면 관계형 DB가 여전히 강하다.”

### Source B. MongoDB Document Model

- 링크: [MongoDB Documents](https://www.mongodb.com/docs/manual/core/document/)
- source type: official docs
- document 중심 저장 구조와 `_id` 기반 식별 개념을 명확히 보여준다.
- raw chunk, note, article, memo 같은 비정형 문서를 저장하는 감각을 설명하기 좋다.

### Source C. Qdrant Search Docs

- 링크: [https://qdrant.tech/documentation/search/search/](https://qdrant.tech/documentation/search/search/)
- source type: official docs
- similarity search가 vector engine의 핵심 문제라는 점을 잘 보여준다.
- vector retrieval은 결국 embedding space에서 가까운 후보를 top-k로 찾는 일이다.

### Source D. Neo4j Graph Database Concepts / Relational to Graph Modeling

- 링크: [Graph Concepts](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/), [Relational to Graph Modeling](https://neo4j.com/docs/getting-started/data-modeling/relational-to-graph-modeling/)
- source type: official docs
- node, relationship, property, traversal이라는 graph-native 관점을 제공한다.
- table join과 graph traversal의 감각 차이를 설명하기 좋다.

## 4. 구조 설명

```mermaid
flowchart LR
    A["Relational"] --> A1["Filter / Join / Aggregate"]
    B["Document"] --> B1["Flexible Raw Content"]
    C["Vector"] --> C1["Semantic Similarity"]
    D["Graph"] --> D1["Relation Traversal"]
```

### SQL / relational

- 강점: 정확한 filter, join, aggregation, consistency
- RAG 연결점: metadata filter, access control, versioning, structured source registry

### Document / NoSQL

- 강점: schema flexibility, raw document 저장, nested structure
- RAG 연결점: chunk 원문 저장, parsing 산출물, annotation 저장

### Vector DB

- 강점: semantic similarity, dense top-k retrieval, ANN search
- RAG 연결점: paraphrase retrieval, dense chunk search, hybrid retrieval

### Graph DB

- 강점: relation traversal, multi-hop query, explainable path
- RAG 연결점: ontology, entity-relation retrieval, Text2Cypher, graph-aware QA

핵심은 어떤 DB가 더 현대적인가가 아니라, 어떤 query pattern이 더 핵심적인가다.

## 5. 한계와 반론

- vector DB만으로 구조적 관계를 잘 설명하기 어렵다.
- graph DB만으로 일반 semantic search 전부를 대체하기 어렵다.
- 관계형 DB는 강력하지만, 자유로운 문서 검색과 dense similarity를 기본 기능으로 제공하지는 않는다.

따라서 실무 시스템은 대개 하나만 고집하지 않고, 저장 구조와 검색 구조를 나눠 조합한다.

## 6. 생각해볼 예시

- 같은 문제를 `table`, `document`, `vector`, `graph` 네 관점에서 어떻게 저장하고 조회할지 표로 비교해 보면 차이가 빨리 잡힌다.
- Lab 5와 연결해서 `문서 format -> metadata -> filter -> vector search` 흐름을 따라가 보면 저장 구조와 retrieval의 연결이 더 분명해진다.
- `SQL만으로 충분한 경우`와 `graph가 꼭 필요한 경우`를 각각 한 예씩 대비해 보면 각 저장소를 덜 과장해서 이해하게 된다.

## 7. 읽고 나서 스스로 설명해보기

- 이 챕터의 핵심은 DB 이름보다 retrieval이 저장 구조와 질의 방식의 문제이기도 하다는 점이다.
- vector DB는 의미 유사성에, graph DB는 관계 탐색에 강하다.
- 문제에 따라서는 Postgres + JSONB + index만으로도 충분히 좋은 baseline이 된다.
- 저장소 선택은 유행보다 query pattern이 먼저다.

## 8. 꼭 기억할 한 줄

> RAG에서 중요한 것은 DB 이름이 아니라,  
> **어떤 구조의 데이터를 어떤 방식으로 다시 찾을 것인가**다.

## 9. 참고 링크

- PostgreSQL JSON/JSONB: [https://www.postgresql.org/docs/current/datatype-json.html](https://www.postgresql.org/docs/current/datatype-json.html)
- MongoDB Documents: [https://www.mongodb.com/docs/manual/core/document/](https://www.mongodb.com/docs/manual/core/document/)
- Qdrant Search: [https://qdrant.tech/documentation/search/search/](https://qdrant.tech/documentation/search/search/)
- Neo4j graph concepts: [https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/)
- Neo4j relational-to-graph modeling: [https://neo4j.com/docs/getting-started/data-modeling/relational-to-graph-modeling/](https://neo4j.com/docs/getting-started/data-modeling/relational-to-graph-modeling/)
