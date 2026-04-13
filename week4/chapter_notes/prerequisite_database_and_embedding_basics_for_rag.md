# Week 4 Prerequisite

## 데이터베이스 / 임베딩 / 벡터 인덱스 기본기

이 문서는 Week 4 수업 전에 먼저 읽어두면 좋은 **prerequisite note**입니다.  
목표는 하나입니다.

> RAG를 “LLM에 문서를 붙이는 기법”으로만 보지 말고,  
> **어떤 데이터를 어떤 구조로 저장하고, 어떤 index와 similarity로 다시 찾아오는가**의 문제로 이해하기

이번 정리는 브라우저의 `database_base` 탭 그룹에 모아 둔 아래 주제들을 하나의 흐름으로 다시 묶은 것입니다.

- SQL
- SQL vs NoSQL
- database index
- query execution / optimizer 감각
- Neo4j / graph database
- word embeddings
- cosine similarity
- vector database
- vector index

---

## 1. 왜 이걸 먼저 알아야 하나

Week 4의 핵심은 결국 **selective context reinjection**입니다.

즉,

- 어떤 정보를 저장할지
- 어떤 단위로 나눌지
- 어떤 방식으로 찾을지
- 찾은 결과를 어떤 근거와 함께 다시 LLM context에 넣을지

를 다룹니다.

그런데 이때 학생이 아래를 구분하지 못하면 RAG가 계속 흐려집니다.

- 관계형 DB와 문서 저장소는 뭐가 다른가
- index는 왜 필요한가
- graph DB는 vector DB와 뭐가 다른가
- embedding은 그냥 숫자 배열이 아니라 무슨 의미인가
- vector index는 왜 “빠른 근사 검색”으로 설명되는가

그래서 Week 4 전에 이 기본기를 먼저 깔아두는 게 좋습니다.

---

## 2. 데이터베이스를 아주 짧게 다시 잡기

데이터베이스는 단순히 “데이터를 저장하는 곳”이 아닙니다.  
더 정확히는 아래 네 가지를 함께 제공하는 시스템입니다.

1. 데이터를 어떤 구조로 저장할지 정한다
2. 데이터를 어떤 언어로 질의할지 정한다
3. 데이터를 빠르게 찾기 위한 index를 둔다
4. 동시에 많은 요청이 와도 일관성을 유지한다

RAG 관점에서 보면 이 네 가지는 각각 아래처럼 바뀝니다.

- 구조: raw document / chunk / metadata / entity / relation
- 질의: keyword query / metadata filter / vector similarity / graph traversal
- index: inverted index / B-tree / ANN index / graph adjacency
- 일관성: 최신 문서 반영, 재색인, 권한, 버전 관리

즉 RAG는 모델만의 문제가 아니라, **검색 시스템 설계 문제**이기도 합니다.

---

## 3. SQL과 NoSQL은 왜 나뉘는가

### SQL 계열

SQL 계열 데이터베이스는 기본적으로 **정해진 schema와 테이블 구조**를 중심으로 동작합니다.

예를 들어:

- `customers`
- `tickets`
- `orders`
- `projects`

같이 row / column 구조가 분명할 때 잘 맞습니다.

장점:

- schema가 명확하다
- join과 filter가 강력하다
- transaction과 consistency가 중요할 때 유리하다
- 숫자 집계, 조건 조회, 운영 데이터 관리에 강하다

약점:

- 자유로운 비정형 문서를 그대로 다루는 데는 불편할 수 있다
- “의미가 비슷한 문서”를 찾는 검색은 기본 기능이 아니다

### NoSQL 계열

NoSQL은 하나의 단일 기술이 아니라 여러 부류를 묶는 말입니다.

- document store
- key-value store
- wide-column store
- graph DB

중요한 포인트는 이겁니다.

> SQL vs NoSQL은 “좋고 나쁨” 비교가 아니라  
> **데이터 구조와 질의 패턴이 다르기 때문에 생긴 분화**다

RAG에서는 보통 raw chunk와 metadata를 document-like 구조로 저장하거나,  
별도의 vector store를 붙이거나,  
relation-heavy query를 위해 graph DB를 씁니다.

---

## 4. Index는 왜 중요한가

index를 모르면 retrieval을 이해하기 어렵습니다.

가장 단순하게 말하면 index는:

> “모든 데이터를 처음부터 끝까지 다 보지 않고도,  
> 찾고 싶은 후보를 빠르게 좁히기 위한 보조 구조”

입니다.

### 관계형 DB에서의 index

관계형 DB에서는 보통 B-tree 계열 index를 씁니다.

예를 들어 `WHERE customer_id = ...` 같은 쿼리를 빨리 처리하기 위해 씁니다.

### 검색 엔진에서의 index

BM25나 keyword search는 inverted index를 씁니다.

예를 들어:

- `죽`이 들어간 문서 목록
- `Incident-27`이 들어간 chunk 목록
- `HorizonAuth`가 들어간 문서 목록

을 바로 찾을 수 있게 합니다.

이게 Lab 1에서 보는 sparse retrieval의 출발점입니다.

### Vector DB에서의 index

vector search는 exact brute-force로 하면 느립니다.  
그래서 보통 ANN(Approximate Nearest Neighbor) index를 둡니다.

대표적으로:

- HNSW
- IVF
- PQ 계열

같은 방식이 나옵니다.

핵심은 **정확히 전부 비교하는 대신, 충분히 가까운 후보를 매우 빠르게 찾는 것**입니다.

### 왜 RAG에서 중요한가

RAG는 결국 online query time에 top-k 후보를 뽑아야 합니다.  
candidate generation이 느리면 전체 파이프라인이 무너집니다.

그래서 retrieval은 모델 이전에 이미 **index 설계 문제**입니다.

---

## 5. Query execution과 optimizer를 왜 알아야 하나

이건 깊게 들어갈 필요는 없지만 감각은 필요합니다.

관계형 DB는 쿼리를 그대로 순진하게 실행하지 않습니다.  
어떤 index를 쓸지, 어떤 순서로 filter와 join을 할지, 어떤 경로가 싼지 계산합니다.

이 감각이 중요한 이유는 RAG에서도 비슷한 일이 벌어지기 때문입니다.

- 먼저 metadata filter를 할지
- 먼저 vector retrieve를 할지
- rerank를 언제 넣을지
- graph traversal을 먼저 할지

같은 선택이 모두 “실행 계획” 문제이기 때문입니다.

즉,

> DB optimizer는 SQL의 실행 계획을 잡고,  
> RAG pipeline designer는 retrieval의 실행 계획을 잡는다

라고 생각하면 됩니다.

Week 4의 top-k, rerank, agentic re-search는 결국 retrieval execution plan을 다루는 내용입니다.

---

## 6. Graph DB와 Neo4j는 왜 따로 보나

Graph DB는 데이터를 table보다 **node와 edge**로 보는 쪽에 가깝습니다.

예를 들어:

- Person
- Team
- Project
- Policy
- Incident
- System

같은 entity가 있고,

- BELONGS_TO
- OWNS
- AFFECTS
- HAS_POLICY
- EXCEPTION_FOR

같은 relation이 연결됩니다.

이 구조가 유리한 질문은 보통 이런 스타일입니다.

- Incident-27에 영향을 준 시스템을 소유한 팀은?
- Atlas 프로젝트와 연결된 정책은?
- SLA 예외가 적용되는 고객 tier와 근거 문서는?

이런 질문은 “비슷한 문서”를 찾는 문제가 아니라 **관계 체인(path)** 을 찾아야 합니다.

그래서 Graph RAG는 vector DB의 대체재가 아니라, **다른 retrieval mode**로 보는 게 맞습니다.

Neo4j는 이 graph retrieval을 실습하기 쉬운 대표 도구입니다.  
Week 4 Lab 4에서 바로 이 감각을 씁니다.

---

## 7. Embedding은 정확히 무엇인가

embedding은 텍스트를 숫자 벡터로 바꾼 것입니다.  
하지만 중요한 건 “숫자로 바꿨다”가 아니라:

> **비슷한 의미나 사용 맥락을 가까운 위치로 보내는 표현 공간**을 만든다

는 점입니다.

### Word embedding

예전 방식의 word embedding은 주로 단어 단위로 의미를 배웁니다.

- Word2Vec
- GloVe

등이 대표적입니다.

핵심은 공기(co-occurrence)입니다.

즉 비슷한 문맥에서 같이 나오는 단어는 비슷한 벡터를 갖게 됩니다.

장점:

- 단순하고 직관적이다
- 단어 수준 의미를 보기 쉽다

약점:

- 문맥에 따라 단어 의미가 바뀌는 걸 잘 못 잡는다
- 문장 전체 의미를 직접 다루긴 어렵다

### Sentence embedding

RAG에서 더 자주 쓰는 건 sentence / chunk embedding입니다.

이쪽은 보통 SBERT, E5, BGE 같은 encoder 계열 모델을 씁니다.

장점:

- chunk 의미 전체를 벡터로 잡기 쉽다
- paraphrase retrieval에 강하다

약점:

- 왜 이 chunk가 가까운지 해석이 덜 직접적일 수 있다
- domain mismatch가 있으면 retrieval 품질이 흔들릴 수 있다

Lab 1은 바로 이 차이를 sparse / Word2Vec / BERT 축으로 비교하는 랩입니다.

---

## 8. Cosine similarity는 왜 계속 나오나

embedding을 만들면 그다음은 보통 “가까운 벡터”를 찾아야 합니다.

여기서 가장 자주 보는 지표가 cosine similarity입니다.

직관은 간단합니다.

- 두 벡터의 길이보다
- 두 벡터의 방향이 얼마나 비슷한지를 본다

즉,

- 방향이 비슷하면 cosine 값이 높다
- 방향이 다르면 낮다

그래서 텍스트 길이나 절대 크기보다 **의미 방향성**을 비교하는 데 자주 씁니다.

물론 모든 벡터 검색이 cosine만 쓰는 건 아닙니다.

- cosine similarity
- dot product
- euclidean distance

등을 쓰기도 합니다.

하지만 수업에서는 cosine을 기본 직관으로 잡아두면 충분합니다.

Lab 1에서 curated pair cosine table을 보는 이유도 여기 있습니다.

---

## 9. Vector Database는 정확히 뭐가 다른가

Vector DB를 “벡터를 저장하는 DB”라고만 말하면 반만 맞습니다.

더 중요한 건 아래 세 가지입니다.

1. embedding vector를 저장한다
2. metadata filter를 함께 처리한다
3. nearest neighbor search를 빠르게 수행한다

즉 vector DB는 보통 아래를 함께 제공하려고 합니다.

- dense vector storage
- ANN index
- metadata filtering
- top-k retrieval API

이걸 이용하면:

- query를 embedding으로 바꾸고
- 비슷한 chunk top-k를 찾고
- source / owner / version / date 같은 metadata로 후보를 더 좁힐 수 있습니다.

RAG에서 vector DB가 자주 등장하는 이유는 이 흐름이 너무 자연스럽기 때문입니다.

하지만 vector DB 하나만으로 모든 retrieval이 해결되진 않습니다.

- exact keyword lookup은 BM25가 더 나을 수 있고
- strict relational lookup은 SQL이 더 나을 수 있고
- relation-heavy query는 graph가 더 나을 수 있습니다.

즉 vector DB는 universal answer가 아니라 **dense similarity retrieval에 최적화된 저장/검색 레이어**입니다.

---

## 10. Vector index는 왜 따로 구분해야 하나

학생들이 자주 헷갈리는 지점이 여기입니다.

- embedding model
- vector database
- vector index

는 서로 다른 층입니다.

### embedding model

텍스트를 벡터로 바꾸는 모델

### vector database

벡터와 metadata를 저장하고 검색 API를 제공하는 시스템

### vector index

그 안에서 nearest neighbor search를 빠르게 만드는 자료구조

즉,

> embedding은 표현의 문제이고,  
> vector index는 검색 속도의 문제이며,  
> vector DB는 저장 + 질의 시스템의 문제다

라고 구분하면 됩니다.

Lab 1 하단 rerank extension에서 top-k와 failure case를 보는 건 표현만의 문제가 아니라,  
candidate generation 구조 자체의 문제라는 점을 연결해 줍니다.

---

## 11. RAG 관점에서 저장소를 다시 보면

Week 4의 내용을 저장소 관점으로 다시 정리하면 아래처럼 볼 수 있습니다.

### 관계형 DB / SQL

적합한 경우:

- 정확한 조건 필터
- 운영 데이터 조회
- structured metadata join

예:

- 특정 고객 등급의 정책 예외 조회
- 특정 프로젝트 owner 조회

### 검색 엔진 / BM25 / inverted index

적합한 경우:

- exact keyword match
- sparse lexical retrieval
- 명시적 용어 기반 후보 생성

예:

- `Incident-27`
- `Gold SLA`
- `retention policy`

### Vector DB

적합한 경우:

- paraphrase retrieval
- semantic chunk search
- dense top-k retrieval

예:

- “일정이 왜 밀렸지?” 같은 표현 차이가 있는 질문
- “비슷한 의미의 회의록/정책 문장” 찾기

### Graph DB

적합한 경우:

- relation-heavy query
- multi-hop path retrieval
- explainable chain tracing

예:

- Incident -> System -> Owner Team
- Project -> Policy -> Customer Tier

이 구분이 머리에 들어오면 Graph RAG를 괜히 멋있는 이름으로 보지 않게 됩니다.

---

## 12. Week 4 랩과 연결되는 포인트

### Lab 1

representation이 retrieval의 시작점이라는 걸 확인합니다.

- sparse
- Word2Vec
- BERT embedding

### Lab 1 하단 extension

representation 비교 바로 뒤에서 candidate generation과 rerank limitation을 붙여 봅니다.

- top-k candidate pool
- rerank
- rerank limitation

### Lab 3

memory와 RAG를 모두 context selection 문제로 봅니다.

- full history vs selective memory
- long context vs vanilla RAG vs agentic RAG

### Lab 4

graph retrieval을 relation retrieval로 봅니다.

- ontology
- triples
- Neo4j
- Cypher

### Lab 5

실무에서는 결국 문서 구조와 운영이 절반이라는 점을 봅니다.

- chunking
- metadata
- eval
- ops

---

## 13. 수업 전에 최소한 이 질문들에는 답할 수 있으면 좋다

1. SQL DB와 vector DB는 어떤 문제를 다르게 푸는가?
2. index는 왜 필요한가?
3. embedding은 왜 keyword search와 다른 retrieval을 가능하게 하는가?
4. cosine similarity는 무엇을 비교하는가?
5. graph DB는 언제 vector search보다 더 자연스러운가?
6. RAG에서 “표현”, “검색”, “재정렬”은 왜 다른 층인가?

---

## 14. 한 줄 요약

Week 4를 준비하는 가장 좋은 문장은 이겁니다.

> RAG는 단순히 문서를 LLM에 붙이는 기술이 아니라,  
> **데이터 표현, 저장 구조, index, similarity, query planning을 함께 설계하는 retrieval system**이다.

---

## 15. YouTube 레퍼런스

아래 영상들은 브라우저의 `database_base` 탭 그룹에 모아 둔 자료들입니다.  
수업 전에 전부 볼 필요는 없고, 개념이 헷갈리는 파트만 골라서 보면 충분합니다.

### 데이터베이스 / SQL

- [SQL Explained in 100 Seconds](https://www.youtube.com/watch?v=zsjvFFKOm3c&t=26s)
- [SQL vs. NoSQL: What's the difference?](https://www.youtube.com/watch?v=Q5aTUc7c4jg)
- [Secret To Optimizing SQL Queries - Understand The SQL Execution Order](https://www.youtube.com/watch?v=BHwzDmr6d7s&t=9s)
- [what is a database index?](https://www.youtube.com/watch?v=Jemuod4wKWo)

### 그래프 데이터베이스

- [Neo4j in 100 Seconds](https://www.youtube.com/watch?v=T6L9EoBy8Zk)

### 임베딩 / 유사도

- [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4&t=234s)
- [Cosine Similarity, Clearly Explained!!!](https://www.youtube.com/watch?v=e9U0QAFbfLI)

### 벡터 데이터베이스 / 인덱스

- [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo)
- [Beyond The Embedding: Vector Indexing](https://www.youtube.com/watch?v=1QdwYWd3S1g)
- [How do vector indexes work?](https://www.youtube.com/watch?v=JhlWsktWBe4)
