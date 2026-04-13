# Ch6. GraphRAG II: Neo4j GraphRAG / Text2Cypher / Graph DB

## 한 줄 핵심

Neo4j 쪽 GraphRAG는 Microsoft GraphRAG와 달리, **graph DB 위에서 relation-aware retrieval과 query execution을 어떻게 붙일 것인가**에 더 가깝다.

## 0. 이 챕터를 왜 보는가

- 같은 “GraphRAG”라는 단어가 다른 vendor에서 서로 다른 문제를 가리킨다.
- 이번 챕터는 graph database, traversal, Text2Cypher, hybrid retrieval을 중심으로 Neo4j framing을 분리해서 설명한다.
- Lab 4의 직접적인 개념 배경이기도 하다.

## 1. 핵심 메시지

- graph DB는 semantic similarity보다 relation traversal에 강하다.
- Neo4j GraphRAG는 vector, fulltext, traversal, Cypher execution, Text2Cypher를 모두 아우르는 graph-aware retrieval pattern에 가깝다.
- Text2Cypher는 self-query 패턴을 구현하는 매우 실용적인 방식이다.

## 2. 먼저 잡고 들어갈 문제의식

vector retrieval은 “무엇이 비슷한가”를 잘 찾지만, 아래 질문에는 약할 수 있다.

- Incident-27에 영향을 준 시스템을 소유한 팀은?
- Atlas 프로젝트와 직접 연결된 정책은?
- 어떤 고객 tier가 특정 예외 조항의 적용 대상인가?

이런 질문은 chunk similarity보다 entity, relation, path가 중요하다. 그래서 graph DB는 retrieval의 다른 mode가 된다.

## 3. 핵심 source

### Source A. Neo4j What Is GraphRAG?

- 링크: [https://neo4j.com/blog/genai/what-is-graphrag/](https://neo4j.com/blog/genai/what-is-graphrag/)
- source type: vendor blog
- vector/fulltext search, neighborhood traversal, path traversal, global query, query template, dynamic Cypher generation, agentic traversal까지 넓게 설명한다.
- vendor framing임을 명시해야 한다. 이 문서는 GraphRAG를 넓은 umbrella term으로 사용한다.

### Source B. Neo4j GraphRAG Python Docs

- 링크: [https://neo4j.com/docs/neo4j-graphrag-python/current/](https://neo4j.com/docs/neo4j-graphrag-python/current/)
- source type: official docs
- vector retriever, hybrid retriever, hybrid-cypher, Text2Cypher, tools retriever 등 실제 구현 경로를 보여준다.
- 여기서 볼 핵심은 graph DB를 retrieval backend와 tool backend로 모두 활용할 수 있다는 점이다.

### Source C. Neo4j User Guide: RAG

- 링크: [https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html)
- source type: official docs
- graph-aware retrieval을 실제 애플리케이션에 연결하는 감각을 준다.
- 문서 기반 실습 설계와 연결하기 좋다.

### Source D. Neo4j Text2Cypher Guide

- 링크: [https://neo4j.com/blog/genai/text2cypher-guide/](https://neo4j.com/blog/genai/text2cypher-guide/)
- source type: vendor blog / practical guide
- schema retrieval -> prompt -> Cypher generation -> execution -> result reinjection 흐름을 보여준다.
- 읽을 때 붙잡을 문장:
  - “LLM이 schema를 읽고 query language를 만들고, DB가 답을 주고, 그 결과가 다시 context가 된다.”

### Source E. freeCodeCamp Graph Intro

- 링크: [https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/](https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/)
- source type: secondary source
- node, edge, traversal 직관을 짧게 보강하는 데 유용하다.

## 4. 구조 설명

```mermaid
flowchart LR
    A["Question"] --> B["Graph-aware Retrieval Choice"]
    B --> C["Vector Search"]
    B --> D["Fulltext Search"]
    B --> E["Neighborhood / Path Traversal"]
    B --> F["Query Template"]
    B --> G["Text2Cypher"]
    C --> H["Evidence"]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I["Answer"]
```

### Graph-aware retrieval 패턴

- vector similarity search
- fulltext search
- node neighborhood traversal
- path traversal
- prebuilt query template
- dynamic Cypher generation
- tool-based graph query

### Text2Cypher workflow

```mermaid
sequenceDiagram
    participant U as User
    participant L as LLM
    participant S as Schema Context
    participant N as Neo4j

    U->>L: Ask relation-heavy question
    S->>L: Provide graph schema
    L->>N: Generate and execute Cypher
    N-->>L: Return rows / paths / nodes
    L-->>U: Build grounded answer
```

1. graph schema를 읽는다.
2. 사용자 질문을 구조화한다.
3. 적절한 Cypher query를 생성한다.
4. DB가 결과를 반환한다.
5. 그 결과를 evidence로 다시 넣어 답변한다.

이 패턴은 RAG와 agent tool use가 만나는 대표적인 예다. Retrieval과 execution이 거의 붙어 있기 때문이다.

## 5. 한계와 반론

- graph modeling이 어렵다. entity resolution, key design, ontology 설계가 필요하다.
- ingestion 비용과 schema drift 관리가 있다.
- relation-heavy query에는 강하지만, 일반적인 semantic search를 모두 대체하지는 못한다.

그래서 graph DB는 vector DB의 replacement가 아니라 complement로 보는 것이 정확하다.

## 6. 생각해볼 예시

- 같은 질문을 `vector search`와 `Cypher path query`로 각각 처리한다고 가정하고 비교해 보면 graph retrieval의 장점이 더 분명해진다.
- Text2Cypher workflow를 `question -> schema -> cypher -> result -> answer`로 단순하게 다시 그려 보면 self-query 패턴이 바로 보인다.
- Lab 4에서 `run_cypher_query()` 같은 tool 패턴과 연결해 보면 실무 감각이 생긴다.

## 7. 읽고 나서 스스로 설명해보기

- Neo4j 쪽 GraphRAG는 문서 community summary보다, relation-aware retrieval과 query execution에 더 가깝다.
- Text2Cypher는 LLM이 스키마를 보고 질의문을 만들어 DB에 묻는 self-query 패턴이다.
- graph DB는 비슷한 문서를 찾는 도구라기보다, 어떻게 연결돼 있는지를 찾는 도구다.
- 이 접근은 vector search를 버리자는 얘기가 아니라, relation-heavy query를 별도 모드로 다루자는 얘기다.

## 8. 꼭 기억할 한 줄

> Neo4j GraphRAG의 핵심은 graph를 저장하는 것이 아니라,  
> **graph 구조를 retrieval과 query execution에 활용하는 것**이다.

## 9. 참고 링크

- Neo4j What Is GraphRAG?: [https://neo4j.com/blog/genai/what-is-graphrag/](https://neo4j.com/blog/genai/what-is-graphrag/)
- Neo4j GraphRAG Python docs: [https://neo4j.com/docs/neo4j-graphrag-python/current/](https://neo4j.com/docs/neo4j-graphrag-python/current/)
- Neo4j RAG user guide: [https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html)
- Text2Cypher guide: [https://neo4j.com/blog/genai/text2cypher-guide/](https://neo4j.com/blog/genai/text2cypher-guide/)
- freeCodeCamp graphs intro: [https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/](https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/)
