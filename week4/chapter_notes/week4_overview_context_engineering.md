# Week 4 Overview

## 한 줄 핵심

Week 4는 RAG, GraphRAG, Memory를 각각 따로 외우는 시간이 아니라, **LLM에게 무엇을 언제 어떤 형식으로 다시 넣을 것인가**를 하나의 축으로 이해하는 시간이다.

## 0. 이 문서를 왜 먼저 보는가

- 이번 주 자료는 이름이 많다. REALM, RAG, Self-RAG, CRAG, GraphRAG, Text2Cypher, Memory Layer를 한 번에 들으면 바로 산만해진다.
- 그래서 먼저 큰 서사를 고정해야 한다.
- 이번 주의 서사는 `prompt -> tool -> retrieval -> memory`가 모두 context engineering의 다른 표현이라는 점이다.

## 1. 이번 주 핵심 메시지

- RAG는 외부 문서를 context로 다시 넣는 장치다.
- Memory는 과거 상호작용과 상태를 context로 다시 넣는 장치다.
- GraphRAG는 vector search의 대체재가 아니라, 구조화된 관계를 retrieval에 활용하는 별도 family다.
- long context는 많이 넣는 능력이지, 잘 고르는 능력과 동일하지 않다.

## 2. 먼저 잡고 들어갈 문제의식

초기 LLM은 강력했지만, 실제 사용에서는 곧바로 세 가지 한계가 드러났다.

1. 최신 정보를 모른다.
2. 내부 문서나 사설 데이터를 모른다.
3. 사실처럼 말하지만 근거와 정확성을 보장하지 못한다.

여기서 자연스럽게 나온 질문이 있다.

> 모델을 계속 다시 학습시키지 말고,  
> 필요한 정보를 바깥에서 가져와 붙이면 안 될까?

이 질문이 retrieval의 출발점이다. 그리고 retrieval이 발전하면서 다시 이런 질문으로 이어진다.

- 무엇을 문서 단위로 자를 것인가?
- top-k는 몇 개가 적절한가?
- 못 찾은 정답을 rerank가 구해줄 수 있는가?
- vector search로 안 되는 질문은 어떻게 할 것인가?
- 과거 대화에서 무엇을 memory로 남겨야 하는가?

## 3. 이번 주 reading path

### 먼저 읽을 것

- [prerequisite_database_and_embedding_basics_for_rag.md](./prerequisite_database_and_embedding_basics_for_rag.md)
- [week4_ch01_why_retrieval.md](./week4_ch01_why_retrieval.md)
- [week4_ch02_vanilla_rag_baseline.md](./week4_ch02_vanilla_rag_baseline.md)
- [week4_ch03_rag_failures_long_context.md](./week4_ch03_rag_failures_long_context.md)

### 그다음 읽을 것

- [week4_ch04_agentic_rag_evolution.md](./week4_ch04_agentic_rag_evolution.md)
- [week4_ch05_microsoft_graphrag.md](./week4_ch05_microsoft_graphrag.md)
- [week4_ch06_neo4j_graphrag_text2cypher.md](./week4_ch06_neo4j_graphrag_text2cypher.md)
- [week4_ch08_memory_layer_policies.md](./week4_ch08_memory_layer_policies.md)

### 필요할 때 참고할 것

- [week4_ch07_database_views_for_rag.md](./week4_ch07_database_views_for_rag.md)
- [week4_appendix_a_document_format_and_parsing.md](./week4_appendix_a_document_format_and_parsing.md)
- [week4_appendix_b_recent_rag_trends.md](./week4_appendix_b_recent_rag_trends.md)

## 4. 학습 흐름

```mermaid
flowchart LR
    A["Why Retrieval?"] --> B["Vanilla RAG Baseline"]
    B --> C["Failure Surface<br/>and Long Context Limits"]
    C --> D["Agentic RAG"]
    D --> E["Microsoft GraphRAG"]
    D --> F["Neo4j GraphRAG"]
    C --> G["Memory Layer"]
    B --> H["Document Format<br/>and Ops"]
```

### 1단계. 왜 retrieval이 필요했는가

- REALM과 RAG는 parametric memory만으로는 부족하다는 문제의식에서 출발한다.
- 핵심은 “모델이 모든 지식을 다 기억해야 한다”는 발상을 버리는 것이다.

### 2단계. Vanilla RAG를 baseline으로 이해하기

- document ingestion
- chunking
- embedding
- index
- query-time retrieval
- rerank
- augmentation
- generation

이 baseline을 정확히 알아야 이후의 모든 이름이 어디를 고치려는지 보인다.

### 3단계. failure surface를 보기

- chunking이 잘못되면 evidence가 깨진다.
- top-k가 작으면 recall이 떨어진다.
- top-k가 너무 크면 noise가 늘어난다.
- long context가 길어져도 relevance selection은 자동 해결되지 않는다.

### 4단계. Agentic RAG로 넘어가기

- retrieval을 고정 단계가 아니라 agent의 행동으로 본다.
- 질문 재작성, 재검색, retrieval quality check, evidence verification이 여기에 들어간다.

### 5단계. GraphRAG를 분리해서 보기

- Microsoft GraphRAG는 corpus structuring과 community summary에 가깝다.
- Neo4j GraphRAG는 graph DB 위의 relation-aware retrieval과 query execution에 가깝다.

### 6단계. Memory Layer로 확장하기

- memory는 저장소보다 write policy 문제다.
- short-term / long-term / semantic / episodic / procedural을 구분해야 한다.
- 결국 memory도 과거 상호작용을 대상으로 한 retrieval layer로 볼 수 있다.

## 5. 이번 주에서 계속 반복할 문장

- retrieval은 search 기능이 아니라 context assembly다.
- 좋은 context는 긴 context와 다르다.
- rerank는 정렬을 고치지, 없는 정답을 소환하지는 못한다.
- GraphRAG는 하나의 단일 정의가 아니라 vendor별 framing이 갈린다.
- memory는 저장보다 승격과 재주입 정책이 중요하다.

## 6. 읽고 나서 스스로 정리할 문장

- 이번 주는 RAG를 기능 이름으로 외우기보다, context를 다시 넣는 시스템으로 연결해서 이해할 수 있어야 한다.
- retrieval은 모델 바깥의 지식을 가져오는 장치이고, memory는 시간축을 따라 쌓인 상태를 다시 가져오는 장치다.
- long context가 커졌다고 retrieval이 사라지는 것이 아니라, relevance selection 문제가 더 중요해진다.
- GraphRAG는 하나의 고정된 제품명이 아니라, 그래프를 retrieval에 어떻게 연결하느냐를 둘러싼 여러 framing이다.

## 7. 꼭 기억할 한 줄

> Week 4의 핵심은 기술 이름이 아니라,  
> **LLM에게 필요한 context를 선별하고 재주입하는 설계 문제**다.
