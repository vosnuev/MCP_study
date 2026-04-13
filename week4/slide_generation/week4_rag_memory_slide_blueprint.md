# [AI Agent Study] 4주차 강의 슬라이드 설계안

## 주제: RAG / Neo4j GraphRAG / Memory Layer

### 목적: NotebookLM이나 직접 PPT 제작에 바로 넣을 수 있는 장표 설계 문서

> 이번 덱의 핵심 메시지  
> **RAG는 외부 지식을 컨텍스트로 가져오는 장치이고, memory는 과거 상호작용과 상태를 다시 컨텍스트로 넣는 장치다.**  
> 그리고 **GraphRAG는 하나의 단일한 구현이 아니라, “그래프를 사용해 retrieval을 구조화하는 방식” 전체를 가리키는 넓은 범주**로 설명하는 것이 안전하다.

---

## 0. 이번 덱을 짤 때 가장 중요한 원칙

이번 주차는 반드시 **하이어 뷰 → 로워 뷰**로 내려가야 합니다.

즉,

1. AI agent 시스템 전체에서 retrieval과 memory가 어디에 붙는가
2. 왜 retrieval이 필요해졌는가
3. vanilla RAG는 어떻게 동작하는가
4. vanilla RAG는 왜 깨지는가
5. 그래서 어떤 진화(Self-RAG / CRAG / Adaptive-RAG / Agentic RAG / RAPTOR / GraphRAG)가 나왔는가
6. GraphRAG는 Microsoft식 GraphRAG와 Neo4j식 GraphRAG를 구분해서 설명해야 한다
7. Graph database, Text2Cypher, SQL/self-query, vector DB, optimizer/index까지 연결한다
8. 마지막으로 memory layer를 RAG의 연장선으로 묶는다

이 순서를 지키면, 학생들이 “기법 이름”이 아니라 **왜 이런 구조가 생겼는지**를 따라올 수 있습니다.

---

## 1. 추천 덱 길이

### 추천 기본 버전

- **본편 20장**

### 시간이 부족할 때 줄이는 방법

- 9장(Self-RAG / CRAG / Adaptive-RAG)을 1장으로 압축
- 12장(Microsoft GraphRAG) + 13장(Neo4j GraphRAG)을 1장으로 압축
- 19장(현실 데이터 / HWP / Markdown) + 20장(최근 동향)을 1장으로 압축

### 발표 시간이 넉넉할 때 추가할 수 있는 선택 Appendix

- Appendix A. 한국 기업 AX / AI-native 전환과 데이터 포맷
- Appendix B. 김학래 교수 / ontology / 지식그래프 사례
- Appendix C. Neo4j 데모 영상 / Text2Cypher 영상 모음
- Appendix D. 최근 논문 추가 리스트

---

## 2. 슬라이드 전체 구조 한눈에 보기

| 슬라이드 | 제목                             | 핵심 역할                                                 |
| -------- | -------------------------------- | --------------------------------------------------------- |
| 1        | 타이틀                           | 이번 주차의 주제 고정                                     |
| 2        | 지난 주차와의 연결               | prompt/context/tool과 retrieval/memory 연결               |
| 3        | RAG가 없던 시절                  | 초기 LLM의 한계와 retrieval 필요성                        |
| 4        | REALM → RAG                      | 기원과 parametric vs non-parametric memory                |
| 5        | Vanilla RAG 시퀀스               | baseline 구조 고정                                        |
| 6        | Vanilla RAG 실패 지점            | 이후 기법이 왜 나왔는지 위한 바닥 깔기                    |
| 7        | Long context myth                | “컨텍스트 길면 RAG 필요 없음” 반박                        |
| 8        | RAG 진화 지도                    | 전체 계보를 한 장에 압축                                  |
| 9        | Self-RAG / CRAG / Adaptive-RAG   | retrieval decision/control 개선                           |
| 10       | RAPTOR / 계층적 retrieval        | 문서 전체 구조를 보는 방향                                |
| 11       | GraphRAG라는 단어는 두 번 쓰인다 | Microsoft vs Neo4j 분리                                   |
| 12       | Microsoft GraphRAG               | corpus graph + community summary 기반 설명                |
| 13       | Neo4j GraphRAG                   | graph DB 기반 retrieval과 공식 패키지 설명                |
| 14       | Text2Cypher / MCP / self-query   | 구조화된 DB 질의와 agent 연결                             |
| 15       | DB 관점에서 보는 RAG             | SQL / NoSQL / Vector / Graph / optimizer / index          |
| 16       | Graph DB는 만능이 아니다         | 쿼리 비용, schema, entity resolution, 언제 SQL로 충분한가 |
| 17       | Memory layer란 무엇인가          | RAG와 memory를 분리해서 정의                              |
| 18       | 무엇을 언제 기억할 것인가        | hot path / background / insertion policy                  |
| 19       | 현실 데이터 문제                 | HWP, 표, Markdown, 문서 파싱, AX 현실                     |
| 20       | 최근 RAG 동향 + 마무리           | 2025~2026 흐름 정리 + takeaway                            |

---

# 3. 슬라이드별 상세 설계

## Slide 1. 타이틀

### 제목

**RAG / GraphRAG / Memory Layer**  
부제: **왜 retrieval이 필요해졌고, memory는 언제/무엇을 저장해야 하는가**

### 핵심 메시지

이번 주는 “검색 기법” 수업이 아니라, **LLM에게 필요한 외부 정보를 어떻게 가져와서 어떤 형식으로 언제 넣을지**를 보는 시간이다.

### 넣을 요소

- 큰 제목
- 부제 1줄
- 우측 하단에 한 줄 메시지:
  - **RAG = external knowledge retrieval**
  - **Memory = interaction/state retrieval**

### 발표 포인트

- 지난 주차의 prompt/context/tool use를 이미 했기 때문에, 이번 주차는 그 연장선이다
- retrieval도 결국 context engineering이다

---

## Slide 2. 지난 주차와의 연결

### 제목

**Prompt / Tool / RAG / Memory는 결국 같은 축이다**

### 핵심 메시지

prompt는 직접 쓰는 context, tool result는 실행해서 가져오는 context, RAG는 검색해서 넣는 context, memory는 과거를 다시 주입하는 context다.

### 넣을 그림

한 줄 도식 추천:

```text
Prompt → Tool Result → Retrieved Knowledge → Memory
        모두 결국 LLM 컨텍스트로 들어감
```

### 넣을 문장

- Prompt engineering은 context engineering의 일부다
- Tool use도 context를 동적으로 구성하는 장치다
- Retrieval과 memory는 “무엇을 넣을까” 문제의 확장판이다

### 발표 포인트

여기서 학생들에게 이번 주차의 철학을 먼저 심어주면, 뒤 슬라이드들이 전부 정리된다.

---

## Slide 3. RAG가 없던 시절: 왜 retrieval이 필요해졌는가

### 제목

**초기 LLM은 왜 retrieval을 필요로 하게 되었나**

### 핵심 메시지

초기 LLM은 강력했지만, **최신 정보 부족 / 근거 부족 / hallucination / 기업 내부 지식 부재 / 재학습 비용**이라는 구조적 한계를 가졌다.

### 추천 구성

좌측:

- 초기 ChatGPT / GPT-3 하이프
- 대학가/언론 반응, “질문을 잘하면 좋은 답이 나온다” 같은 초기 사용 경험

우측:

- frozen parametric knowledge
- 최신 정보 부재
- 내부 문서 모름
- 잘못된 근거 생성 가능
- 다시 학습시키는 비용 큼

### 추천 자료

- REALM
- RAG 논문 도입부
- 초기 대학가 뉴스 예시(선택)

### 참고 링크

- REALM: https://arxiv.org/abs/2002.08909
- RAG: https://arxiv.org/abs/2005.11401
- 초기 대학가 뉴스 예시: https://news.sbs.co.kr/news/endPage.do?news_id=N1007078750

### 발표 포인트

- “모델이 똑똑하니까 다 알겠지”가 아니라, **학습된 것만 안다**는 점을 다시 고정
- retrieval은 토큰 제한 때문에만 나온 게 아니라 **지식 업데이트 비용 문제** 때문에도 중요해졌다고 설명

---

## Slide 4. REALM → RAG

### 제목

**기원: REALM에서 RAG로**

### 핵심 메시지

RAG는 “모델 안에 다 넣자”가 아니라, **모델은 읽고 답하는 법을 알고, 지식은 바깥에서 가져오자**는 발상이다.

### 꼭 넣을 개념

- **parametric memory** = 모델 가중치 내부의 지식
- **non-parametric memory** = 외부 문서 코퍼스 + index
- retrieval을 inference-time augmentation으로 사용

### 그림 추천

2칸 비교 표:

| Parametric       | Non-parametric           |
| ---------------- | ------------------------ |
| 모델 weights     | 외부 문서/DB             |
| 업데이트 비용 큼 | 업데이트 상대적으로 쉬움 |
| provenance 약함  | provenance 확보 가능     |

### 참고 링크

- REALM: https://arxiv.org/abs/2002.08909
- RAG: https://arxiv.org/abs/2005.11401

### 발표 포인트

- “memory”라는 단어를 여기서 한 번 먼저 꺼내면, 뒤의 memory layer로 연결하기 좋다

---

## Slide 5. Vanilla RAG 시퀀스

### 제목

**Vanilla RAG를 구조적으로 이해하기**

### 핵심 메시지

Vanilla RAG는 단순하지만, 이후 모든 고급 기법은 결국 이 baseline의 어느 지점을 고친 것이다.

### 꼭 넣을 시퀀스

#### 오프라인

문서 수집 → chunking → embedding → index 생성

#### 온라인

질문 입력 → query embedding → top-k retrieval → (optional) rerank → prompt augmentation → generation

### 그림 추천

시퀀스 다이어그램 형태로 2단 분리:

- indexing pipeline
- query-time pipeline

### 꼭 넣을 문장

> **Vanilla RAG를 알아야, 이후 기법들이 뭘 고치려는지 보인다.**

### 참고 링크

- 원 논문: https://arxiv.org/abs/2005.11401
- Microsoft GraphRAG baseline 비교용: https://microsoft.github.io/graphrag/

### 발표 포인트

이 장은 반드시 천천히.  
학생들이 “RAG가 그냥 검색 후 붙이기”라는 감각을 정확히 잡아야 한다.

---

## Slide 6. Vanilla RAG가 깨지는 지점

### 제목

**RAG는 어디서 망가지는가**

### 핵심 메시지

RAG의 품질 문제는 “LLM이 멍청해서”가 아니라, **chunking / embedding / indexing / top-k / rerank / augmentation** 전 구간에서 터진다.

### 추천 구성

왼쪽에 파이프라인 6개 박스, 오른쪽에 실패 원인 매칭:

- chunking 실패: 문맥 단위가 깨짐
- embedding 성능 부족: 의미 보존 실패
- vector index/ANN 근사: 검색 미스
- top-k 하드코딩: 너무 많이 넣거나 너무 적게 넣음
- reranking 부재: 비슷하지만 덜 중요한 문서가 위로 옴
- prompt placement 실패: retrieved docs를 넣었지만 모델이 제대로 활용 못함

### 발표 포인트

- 여기서 **retrieval quality = answer quality**라는 감각을 심어줘야 한다
- 네가 말한 “임베딩 엔진 자체의 품질 차이”, “top-k는 개발자가 대충 정해놓는 경우가 많다”는 코멘트를 꼭 붙이면 좋다

---

## Slide 7. Long context myth

### 제목

**컨텍스트 길어졌다고 RAG가 끝난 게 아니다**

### 핵심 메시지

컨텍스트 윈도우가 커져도, **relevance selection 문제는 사라지지 않는다**.  
길게 넣는 것과 잘 넣는 것은 다르다.

### 꼭 넣을 포인트

- long context ≠ retrieval solved
- relevant info를 다 넣는다고 모델이 다 잘 쓰는 건 아님
- Lost in the Middle
- context overloading
- noise가 많으면 오히려 성능 저하

### 시각화 아이디어

- U-shape 그림
- beginning / middle / end 위치별 성능 저하 도식

### 참고 링크

- Lost in the Middle: https://arxiv.org/abs/2307.03172
- Agentic RAG SoK에서 long context 한계 요약: https://arxiv.org/abs/2603.07379

### 발표 포인트

이 장에서 네가 평소 강하게 말하는  
“문서 전체 넣으면 다 해결된다는 건 잘못된 아이디어”  
를 명확하게 찍어주면 좋다.

---

## Slide 8. RAG 진화 지도

### 제목

**Vanilla RAG 이후, 무엇이 어떻게 진화했는가**

### 핵심 메시지

최근 RAG는 단순 벡터 검색 하나에서 끝나지 않고, **selective retrieval / corrective loop / adaptive routing / hierarchical abstraction / graph structure / agentic orchestration** 쪽으로 퍼졌다.

### 추천 구성

하나의 진화 맵:

```text
REALM → RAG → Self-RAG / CRAG / Adaptive-RAG
                ↘ RAPTOR
                ↘ Agentic RAG
                ↘ GraphRAG (MS / Neo4j / LightRAG 등)
```

### 발표 포인트

- 여기서는 깊게 설명하지 말고 “지도”만 보여준다
- 다음 2~6장의 개요라는 감각으로 사용

---

## Slide 9. Self-RAG / CRAG / Adaptive-RAG

### 제목

**retrieve할지, 어떻게 고칠지, 얼마나 복잡하게 갈지**

### 핵심 메시지

최근 RAG의 핵심 변화 중 하나는 **항상 retrieve하지 않고, retrieval 자체를 판단/수정/라우팅하는 방향**이다.

### 3분할 설명

#### Self-RAG

- retrieval이 항상 필요한 건 아님
- 모델이 retrieve / critique / generate를 함께 학습

#### CRAG

- 검색 결과 품질이 나쁘면 corrective action
- retrieval evaluator + web search extension + filtering

#### Adaptive-RAG

- 질문 난이도/복잡도에 따라 no retrieval / simple retrieval / iterative retrieval 선택

### 참고 링크

- Self-RAG: https://arxiv.org/abs/2310.11511
- CRAG: https://arxiv.org/abs/2401.15884
- Adaptive-RAG: https://arxiv.org/abs/2403.14403
- Self-Routing RAG: https://arxiv.org/abs/2504.01018

### 발표 포인트

이 장의 한 줄은 이거다:

> **최근 RAG는 “무조건 검색”이 아니라, 검색 여부와 전략 자체를 결정하는 방향으로 이동했다.**

---

## Slide 10. RAPTOR / 계층적 retrieval

### 제목

**문서 전체 구조를 보기 위한 계층적 retrieval**

### 핵심 메시지

flat chunk retrieval은 문서 전체의 구조적 의미를 놓치기 쉽다.  
그래서 **요약 트리 / 계층적 abstraction**이 등장했다.

### 꼭 넣을 포인트

- recursive embedding / clustering / summarization
- 긴 문서의 서로 다른 추상화 수준에서 retrieval
- 문서 전체를 holistically 이해하려는 방향

### 참고 링크

- RAPTOR: https://arxiv.org/abs/2401.18059

### 발표 포인트

이 장은 Microsoft GraphRAG로 넘어가기 전 브릿지 역할이다.  
“문서 chunk만 뽑는 게 아니라, 문서 구조를 요약해서 보자”라는 아이디어를 깔아준다.

---

## Slide 11. GraphRAG라는 단어는 두 번 쓰인다

### 제목

**GraphRAG를 하나로 설명하면 오히려 헷갈린다**

### 핵심 메시지

수업에서는 **GraphRAG를 최소 두 가지 맥락으로 분리해서 설명**하는 것이 좋다.

### 반드시 넣을 표

| 종류               | 무엇을 강조하나                                                                                     | 대표 예시                   |
| ------------------ | --------------------------------------------------------------------------------------------------- | --------------------------- |
| Microsoft GraphRAG | corpus에서 graph를 추출하고 community summary를 만들어 query-time에 활용                            | Microsoft Research GraphRAG |
| Neo4j식 GraphRAG   | graph database/knowledge graph에 저장된 구조와 traversal, Text2Cypher, hybrid/vector retriever 활용 | Neo4j GraphRAG              |

### 꼭 넣을 문장

> **GraphRAG는 단일 제품명이 아니라, 그래프를 retrieval에 활용하는 설계 패턴들의 묶음으로 보는 편이 정확하다.**

### 발표 포인트

이 장이 있으면, 학생들이 “GraphRAG=무조건 Microsoft 거” 혹은 “GraphRAG=무조건 Neo4j 거”로 착각하지 않는다.

---

## Slide 12. Microsoft GraphRAG

### 제목

**Microsoft GraphRAG: corpus를 graph로 요약하는 방식**

### 핵심 메시지

Microsoft GraphRAG는 **raw text → knowledge graph → community hierarchy → summary → query modes**라는 흐름으로 설명하는 것이 가장 깔끔하다.

### 꼭 넣을 포인트

- corpus를 TextUnits로 자름
- entity / relationship / claim 추출
- community hierarchy 생성
- bottom-up summary
- query mode:
  - Global Search
  - Local Search
  - DRIFT Search
  - Basic Search

### 시각 자료

- Microsoft GraphRAG 공식 process 그림 참고
- query mode 비교 표

### 참고 링크

- 공식 overview: https://microsoft.github.io/graphrag/
- query overview: https://microsoft.github.io/graphrag/query/overview/
- get started: https://microsoft.github.io/graphrag/get_started/

### 발표 포인트

- Microsoft GraphRAG는 “graph DB 제품” 수업이 아니라, **문서 코퍼스를 계층적 graph index로 보는 retrieval 방법론**이라는 점을 강조
- baseline RAG가 holistic 질문에 약하다는 논지와 연결

---

## Slide 13. Neo4j GraphRAG

### 제목

**Neo4j GraphRAG: graph database를 retrieval backend로 쓰는 방식**

### 핵심 메시지

Neo4j GraphRAG는 **graph DB + vector retrieval + traversal + Cypher query generation**을 묶어서 설명하는 것이 좋다.

### 꼭 넣을 포인트

- Neo4j 공식 GraphRAG Python package 존재
- KG construction pipeline 제공
- retriever 종류:
  - Vector Retriever
  - Vector Cypher Retriever
  - Vector DB Retriever
- graph search와 vector search를 같이 쓸 수 있음

### 추천 구조

왼쪽: package overview  
오른쪽: retriever 종류와 용도

### 참고 링크

- What is GraphRAG?: https://neo4j.com/blog/genai/what-is-graphrag/
- Neo4j GraphRAG Python package: https://neo4j.com/developer/genai-ecosystem/graphrag-python/
- docs: https://neo4j.com/docs/neo4j-graphrag-python/current/
- RAG user guide: https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html
- Python + OpenAI + GraphRAG guide: https://neo4j.com/developer/languages/python/code-guides/python-openai-graphrag/

### 발표 포인트

- Neo4j식 GraphRAG는 “문서를 graph로 요약”하는 이야기보다는  
  **이미 graph라는 저장 구조를 가지고 retrieval과 generation을 연결하는 이야기**에 더 가깝다
- 이게 네가 말한 “실제로 그래프 데이터베이스를 다루는 회사의 GraphRAG” 맥락이다

---

## Slide 14. Text2Cypher / MCP / self-query

### 제목

**자연어 질의를 구조화된 DB 질의로 바꾸기**

### 핵심 메시지

GraphRAG를 벡터 검색의 대체물로만 보면 좁다.  
실무에서는 **자연어 → schema 이해 → Cypher/SQL 생성 → DB 결과 retrieval** 흐름도 매우 중요하다.

### 꼭 넣을 포인트

- Text2Query의 한 예로 Text2Cypher
- schema retrieval이 중요
- agent가 schema를 보고 self-query 가능
- Neo4j MCP server는 schema 탐색, query 실행 등을 제공
- ReAct 패턴과 잘 결합됨

### 추천 도식

```text
User Question
→ Schema Retrieval
→ Query Generation(Text2Cypher)
→ DB Execution
→ Result
→ LLM Answer
```

### 참고 링크

- Text2Cypher guide: https://neo4j.com/blog/genai/text2cypher-guide/
- Neo4j MCP docs: https://neo4j.com/docs/mcp/current/
- Neo4j MCP repo: https://github.com/neo4j/mcp
- MCP integration overview: https://neo4j.com/developer/genai-ecosystem/model-context-protocol-mcp/

### 영상 자료

- Neo4j GraphRAG workshop: https://neo4j.com/videos/road-to-nodes-mastering-retrieval-augmented-generation-with-the-graphrag-python-package/
- Neo4j Live: Essential GraphRAG: https://neo4j.com/videos/neo4j-live-essential-graphrag/
- 공개 YouTube 실습 예시(한국어): https://www.youtube.com/watch?v=8uAVVJndHDw

### 발표 포인트

- 여기서 “그래프 DB는 이미지 자체를 저장하고 끝” 식이 아니라, **schema-aware query interface**로도 설명해야 한다
- SQL/self-query로도 비슷한 흐름이 가능하다는 점을 바로 다음 장과 연결

---

## Slide 15. DB 관점에서 보는 RAG

### 제목

**RAG를 DB 관점으로 다시 보기: SQL / NoSQL / Vector / Graph**

### 핵심 메시지

RAG는 결국 **외부 persistence layer에서 context를 가져오는 문제**다.  
그래서 어떤 DB를 쓰느냐는 유행보다 **데이터 구조와 query pattern**의 문제다.

### 꼭 넣을 표

| 저장/질의 방식 | 강점                          | 약점                        | 언제 좋은가                          |
| -------------- | ----------------------------- | --------------------------- | ------------------------------------ |
| SQL            | 정합성, join, optimizer       | 비정형/유사도 검색에는 불편 | 명확한 스키마와 트랜잭션             |
| Document DB    | 유연한 문서 저장              | 관계 탐색 약함              | 문서 중심 서비스                     |
| Vector DB      | semantic similarity           | 관계/구조 정보 약함         | 비슷한 문장/문서 검색                |
| Graph DB       | relation traversal, multi-hop | 모델링 비용, query cost     | 관계 중심/ontology/entity resolution |

### 넣을 코멘트

- GraphQL analogy: 프론트가 필요한 필드를 질의하는 방식처럼, agent도 structured backend에 self-query할 수 있음
- 하지만 GraphQL과 graph DB는 같은 개념이 아님
- optimizer와 index를 잘 활용하는 전통 DB 관점도 여전히 중요

### 추천 참고 링크

- freeCodeCamp Neo4j course: https://www.freecodecamp.org/news/learn-neo4j-database-course/
- freeCodeCamp graphs intro: https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/
- freeCodeCamp relational DB basics: https://www.freecodecamp.org/news/learn-relational-database-basics-key-concepts-for-beginners/
- freeCodeCamp DB system design: https://www.freecodecamp.org/news/an-introduction-to-database-system-design/

### 발표 포인트

- “그래프가 최신이라서 좋은 것”이 아니라, **관계가 핵심이면 graph가 맞고, 테이블이 핵심이면 SQL이 맞다**는 식으로 정리

---

## Slide 16. Graph DB는 만능이 아니다

### 제목

**그래프 데이터베이스도 비용과 운영의 문제를 가진다**

### 핵심 메시지

Graph DB가 vector DB보다 무조건 상위가 아니다.  
오히려 **schema 설계, entity resolution, query cost, traversal depth, update governance**라는 추가 비용이 생긴다.

### 꼭 넣을 포인트

- relation이 많다고 다 graph가 답은 아님
- query cost / traversal cost 고려 필요
- entity resolution이 안 되면 duplicate node가 쌓임
- schema drift / update governance 필요
- 어떤 경우는 SQL + self-query가 더 낫다

### 발표 포인트

이 장이 중요하다.  
여기서 hype를 한 번 눌러줘야 한다.  
“그래프 좋다”가 아니라 **언제 좋고 언제 아닌가**를 설명해야 한다.

---

## Slide 17. Memory layer란 무엇인가

### 제목

**RAG와 memory는 어떻게 다른가**

### 핵심 메시지

RAG는 보통 외부 knowledge retrieval이고, memory는 **사용자/세션/작업 이력/상태**를 다시 넣는 retrieval이다.

### 반드시 넣을 비교 표

| 항목         | RAG                      | Memory                                      |
| ------------ | ------------------------ | ------------------------------------------- |
| 주 대상      | 외부 문서/지식           | 사용자 정보/대화 이력/작업 상태             |
| 목적         | 사실 grounding           | 개인화, 장기 과업 지속, state continuity    |
| 주 저장 단위 | 문서/chunk/entity        | fact, preference, event, summary, procedure |
| 주 실패      | 검색 미스, noisy context | 잘못 저장, 과도 저장, stale memory          |

### 꼭 넣을 개념

- short-term memory
- long-term memory
- semantic / episodic / procedural memory

### 참고 링크

- LangGraph memory: https://docs.langchain.com/oss/python/langgraph/memory
- LangMem: https://langchain-ai.github.io/langmem/
- OpenAI Agents sessions: https://openai.github.io/openai-agents-python/sessions/
- MemGPT: https://arxiv.org/abs/2310.08560
- Mem0 docs: https://docs.mem0.ai/

### 발표 포인트

- “memory layer는 그냥 채팅 로그 저장이 아니다”를 반드시 강조

---

## Slide 18. 무엇을 언제 기억할 것인가

### 제목

**Memory의 진짜 문제는 저장소가 아니라 정책이다**

### 핵심 메시지

중요한 건 “어디에 저장하느냐”보다 **언제 저장하느냐 / 무엇을 저장하느냐 / 얼마나 압축하느냐**다.

### 추천 구성

좌측: memory insertion 정책  
우측: retrieval 정책

#### 넣을 포인트

- hot path vs background write
- immediately useful facts vs later summarization
- user preference는 장기 저장 가능
- 일회성 중간 상태는 short-term에만
- retrieval에도 score / freshness / salience 필요

### 꼭 넣을 문장

> **Memory layer는 storage가 아니라 policy layer다.**

### 발표 포인트

- MCP memory server나 personal memory server 류도 결국 이 문제를 품고 있다는 걸 언급
- “기억하는 기능”은 쉬워 보여도, 실제론 **삽입 시점 / 삭제 시점 / 중요도 판별**이 핵심이라는 점을 강조

---

## Slide 19. 현실 데이터 문제: HWP / 표 / Markdown / AX

### 제목

**실무에서는 retrieval보다 문서 포맷과 파싱이 먼저 터진다**

### 핵심 메시지

기업/기관의 현실 데이터는 깨끗한 Markdown 문서가 아니라, **HWP / Word / PDF / 표 / 스캔 / 들쭉날쭉한 서식**이다.  
그래서 retrieval 이전에 parsing, structuring, normalization이 진짜 문제다.

### 넣을 포인트

- HWP/표/양식 파싱 난이도
- 컴퓨터 비전 / OCR / layout parsing 필요성
- AI-friendly document format 필요
- Markdown 전환의 의미
- 구조화가 잘 되어야 RAG, memory, self-query 모두 쉬워짐

### 추천 참고 링크

- 국가AI전략위 markdown 전환: https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363
- 관련 뉴스: https://www.mt.co.kr/tech/2026/03/05/2026030509143133476

### 발표 포인트

- 이 장에서 “왜 정부/기업이 문서 형식을 바꾸려 하는가”를 retrieval 문맥으로 연결
- 학생들에게 **RAG는 검색 문제가 아니라 데이터 엔지니어링 문제이기도 하다**는 인식을 주기 좋다

---

## Slide 20. 최근 RAG 동향 + 마무리

### 제목

**최근 동향: RAG는 지금 어디로 가고 있는가**

### 핵심 메시지

최근 RAG는 단순 top-k vector retrieval에서 벗어나, **selective / corrective / hierarchical / graph-structured / agentic / multimodal / privacy-aware / evaluation-aware** 방향으로 이동 중이다.

### 추천 구성

아래 7개 키워드를 1장에 깔끔하게 배치:

1. **Selective retrieval**
   - Self-RAG, Adaptive-RAG, SR-RAG
2. **Corrective / repair loops**
   - CRAG, failure-aware repair
3. **Hierarchical abstraction**
   - RAPTOR, community summaries
4. **Graph-structured retrieval**
   - Microsoft GraphRAG, Neo4j GraphRAG, LightRAG
5. **Agentic orchestration**
   - Agentic RAG, A-RAG, multi-agent RAG
6. **Multimodal RAG**
   - text + image + table + layout
7. **Robustness / privacy / evaluation**
   - privacy-protected RAG, RAGBench, reranking/context pruning

### 여기서 꼭 해줄 코멘트

- Agentic RAG가 무조건 더 낫다는 보장은 없음
- 최근 비교 연구들은 **explicit reranking과 context pruning**이 여전히 강력하다고 말함
- production에서는 fancy architecture보다 **retrieval quality, evaluation, latency, cost**가 더 중요할 수 있음

### 참고 링크

- Agentic RAG survey: https://arxiv.org/abs/2501.09136
- Agentic RAG SoK: https://arxiv.org/abs/2603.07379
- Comprehensive RAG survey (2025): https://arxiv.org/abs/2506.00054
- GraphRAG survey (2024): https://arxiv.org/abs/2408.08921
- GraphRAG customized survey (2025): https://arxiv.org/abs/2501.13958
- Multimodal RAG survey: https://arxiv.org/abs/2504.08748
- LightRAG: https://arxiv.org/abs/2410.05779
- Is Agentic RAG worth it?: https://arxiv.org/abs/2601.07711
- A-RAG: https://arxiv.org/abs/2602.03442
- Self-Routing RAG: https://arxiv.org/abs/2504.01018
- Privacy-protected RAG for KGQA: https://arxiv.org/abs/2508.08785

### 발표 포인트

마지막 한 줄은 이렇게 끝내면 좋다.

> **RAG의 미래는 “더 많이 검색”이 아니라, “더 구조적으로, 더 선택적으로, 더 평가 가능하게 검색”하는 쪽으로 가고 있다.**

---

# 4. 장표 제작 시 꼭 넣으면 좋은 시각 자료

## 필수 시각 자료

1. Vanilla RAG 시퀀스 다이어그램
2. Vanilla failure map
3. Lost in the Middle U-shape 도식
4. RAG evolution map
5. Microsoft GraphRAG process 그림
6. Neo4j GraphRAG retriever 구조 그림
7. Text2Cypher workflow 도식
8. RAG vs Memory 비교 표
9. 현실 데이터 포맷 문제 예시(HWP/PDF/표)
10. 최근 동향 1장 요약 카드

## 있으면 더 좋은 자료

- 초기 ChatGPT 하이프 기사 캡처
- Neo4j GraphRAG / Text2Cypher 유튜브 썸네일
- freeCodeCamp Neo4j course 썸네일
- Markdown 전환 기사 캡처

---

# 5. Neo4j GraphRAG 관련해서 꼭 구분해서 말할 문장

수업 중 아래 문장을 그대로 써도 좋습니다.

### 문장 1

**Microsoft GraphRAG는 문서 코퍼스에서 graph를 추출해 hierarchical summary index를 만드는 접근이고, Neo4j GraphRAG는 graph database를 retrieval backend로 삼아 traversal·vector·Cypher 질의를 결합하는 접근이다.**

### 문장 2

**그래프 데이터베이스는 벡터 검색을 없애는 도구가 아니라, 관계와 구조를 더 잘 다루기 위한 보완재다.**

### 문장 3

**Text2Cypher는 “자연어 → 구조화된 DB 질의”의 예시이고, agent가 schema를 보고 self-query하는 패턴을 설명하기에 아주 좋다.**

### 문장 4

**Graph DB도 만능은 아니다. 쿼리 비용, 스키마 설계, entity resolution, 운영 복잡도라는 비용이 따라온다.**

---

# 6. 최근 동향 장에서 말하면 좋은 문장

### 문장 1

**최근 RAG는 retrieve-first static pipeline에서, retrieve-or-not / retrieve-again / route / critique / repair를 포함한 control problem으로 바뀌고 있다.**

### 문장 2

**요즘의 핵심은 “더 많이 넣기”가 아니라, “무엇을 넣지 말아야 하는가”를 잘 결정하는 것이다.**

### 문장 3

**Agentic RAG는 멋있어 보이지만, production에서는 reranking, pruning, evaluation, latency 관리가 여전히 매우 중요하다.**

### 문장 4

**GraphRAG와 Multimodal RAG는 문서와 지식을 더 구조적으로 다루려는 같은 흐름 위에 있다.**

---

# 7. NotebookLM / 슬라이드 생성용 입력 프롬프트 초안

아래 문장을 NotebookLM이나 슬라이드 생성기 입력으로 사용할 수 있습니다.

```text
이 강의는 AI agent 스터디 4주차 강의로, 주제는 RAG / GraphRAG / Memory Layer이다.
지난 주차에서 prompt engineering, context engineering, tool use를 다뤘다는 전제를 유지하고,
이번 강의는 “LLM에게 필요한 외부 정보를 어떻게 가져와 어떤 형식으로 언제 넣는가”를 설명하는 흐름으로 구성한다.

슬라이드는 하이어 뷰에서 로워 뷰로 내려가야 하며,
1) retrieval 필요성,
2) REALM과 RAG의 기원,
3) vanilla RAG 시퀀스,
4) vanilla RAG failure,
5) long context myth,
6) Self-RAG / CRAG / Adaptive-RAG / RAPTOR,
7) GraphRAG를 Microsoft 방식과 Neo4j 방식으로 분리,
8) Neo4j GraphRAG / Text2Cypher / MCP,
9) SQL / NoSQL / Vector / Graph DB 관점,
10) memory layer와 insertion policy,
11) HWP / Markdown / 현실 데이터 포맷 문제,
12) 최근 RAG 동향
순으로 정리한다.

슬라이드는 단순 나열이 아니라, 왜 이런 구조가 등장했는지 설명하는 스토리라인으로 구성하라.
```

---

# 8. 장표 제작에 바로 쓸 수 있는 참고 자료 묶음

## 핵심 논문 / 문서

- REALM — https://arxiv.org/abs/2002.08909
- RAG — https://arxiv.org/abs/2005.11401
- Lost in the Middle — https://arxiv.org/abs/2307.03172
- Self-RAG — https://arxiv.org/abs/2310.11511
- CRAG — https://arxiv.org/abs/2401.15884
- Adaptive-RAG — https://arxiv.org/abs/2403.14403
- RAPTOR — https://arxiv.org/abs/2401.18059
- Microsoft GraphRAG — https://microsoft.github.io/graphrag/
- GraphRAG survey — https://arxiv.org/abs/2408.08921
- GraphRAG customized survey — https://arxiv.org/abs/2501.13958
- Comprehensive RAG survey — https://arxiv.org/abs/2506.00054
- Agentic RAG survey — https://arxiv.org/abs/2501.09136
- Agentic RAG SoK — https://arxiv.org/abs/2603.07379
- Multimodal RAG survey — https://arxiv.org/abs/2504.08748
- LightRAG — https://arxiv.org/abs/2410.05779
- Self-Routing RAG — https://arxiv.org/abs/2504.01018
- Is Agentic RAG worth it? — https://arxiv.org/abs/2601.07711
- A-RAG — https://arxiv.org/abs/2602.03442

## Neo4j / GraphRAG / Text2Cypher

- What is GraphRAG? — https://neo4j.com/blog/genai/what-is-graphrag/
- Neo4j GraphRAG Python package — https://neo4j.com/developer/genai-ecosystem/graphrag-python/
- Neo4j GraphRAG docs — https://neo4j.com/docs/neo4j-graphrag-python/current/
- Neo4j RAG User Guide — https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html
- Python, OpenAI & GraphRAG — https://neo4j.com/developer/languages/python/code-guides/python-openai-graphrag/
- Text2Cypher Guide — https://neo4j.com/blog/genai/text2cypher-guide/
- Neo4j MCP docs — https://neo4j.com/docs/mcp/current/
- Neo4j MCP repo — https://github.com/neo4j/mcp

## 영상 자료

- Neo4j GraphRAG workshop — https://neo4j.com/videos/road-to-nodes-mastering-retrieval-augmented-generation-with-the-graphrag-python-package/
- Neo4j Live: Essential GraphRAG — https://neo4j.com/videos/neo4j-live-essential-graphrag/
- Neo4j Live: Multimodal GraphRAG — https://neo4j.com/videos/neo4j-live-advancing-graphrag-text-images-and-audio-for-multimodal-intelligence/
- NODES 2024 video hub — https://neo4j.com/video/nodes-2024/
- freeCodeCamp Neo4j course — https://www.freecodecamp.org/news/learn-neo4j-database-course/

## Memory / Agent runtime

- LangGraph memory — https://docs.langchain.com/oss/python/langgraph/memory
- LangMem — https://langchain-ai.github.io/langmem/
- OpenAI Agents sessions — https://openai.github.io/openai-agents-python/sessions/
- MemGPT — https://arxiv.org/abs/2310.08560
- Mem0 — https://docs.mem0.ai/

## 한국 맥락

- 국가AI전략위 markdown 전환 — https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363
- 관련 뉴스 — https://www.mt.co.kr/tech/2026/03/05/2026030509143133476

---

# 9. 마지막 정리

이번 장표의 핵심은 아래 네 문장으로 요약됩니다.

1. **RAG는 외부 지식을 현재 컨텍스트로 가져오는 장치다.**
2. **Memory는 과거 상호작용과 상태를 다시 현재 컨텍스트로 가져오는 장치다.**
3. **GraphRAG는 벡터 검색을 대체하는 마법이 아니라, 관계와 구조를 retrieval에 추가하는 방식이다.**
4. **최근 RAG의 방향은 “더 많이 검색”이 아니라 “더 선택적으로, 더 구조적으로, 더 평가 가능하게 검색”하는 쪽이다.**
