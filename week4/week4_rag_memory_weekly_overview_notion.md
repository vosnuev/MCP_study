# [AI Agent Study] 4주차 안내
## 주제: RAG / GraphRAG / Memory Layer
### 부제: 왜 retrieval이 필요해졌고, memory는 언제/무엇을 저장해야 하는가

> 이번 주 한 줄 요약  
> **RAG는 외부 지식을 컨텍스트로 가져오는 장치이고, memory는 과거 상호작용과 상태를 컨텍스트로 다시 넣는 장치다.**

---

## 0. 이번 주를 왜 이렇게 구성했나

지난 시간까지 우리는 이미 다음 메시지를 깔아두었습니다.

- prompt engineering은 더 큰 **context engineering**의 일부다
- tool use도 결국 **필요한 정보를 동적으로 context에 넣는 장치**다
- agent는 마법이 아니라, **모델 출력 + runtime 실행 + context management + tool integration**의 조합이다

이번 주는 그다음 단계입니다.

즉,

- prompt는 **직접 쓰는 context**
- tool result는 **실행해서 가져오는 context**
- RAG는 **외부 문서를 검색해서 넣는 context**
- memory는 **과거 상호작용과 상태를 다시 넣는 context**

라는 식으로 하나의 축으로 정리해 보는 시간입니다.

---

## 1. 이번 주 핵심 질문

이번 시간에는 아래 질문들을 중심으로 봅니다.

1. 왜 초기 LLM만으로는 최신 정보와 정확한 사실성을 보장하기 어려웠을까?
2. 왜 그래서 retrieval이라는 아이디어가 필요해졌을까?
3. REALM과 RAG는 각각 무엇을 문제로 보고 있었을까?
4. Vanilla RAG는 정확히 어떤 순서로 동작하고, 어디서 실패할까?
5. long context가 길어졌다고 해서 정말 RAG가 필요 없어졌을까?
6. 왜 Static RAG에서 Self-RAG / CRAG / Adaptive-RAG / Agentic RAG로 발전했을까?
7. GraphRAG는 정확히 무엇이고, 왜 같은 단어가 서로 다른 방식으로 쓰일까?
8. graph database는 vector search와 무엇이 다르고, 언제 도움이 될까?
9. memory layer는 단순히 대화 로그를 다 저장하는 것이 아니라, **언제 무엇을 기록할지 결정하는 정책**이라고 볼 수 있을까?
10. 실제 회사 데이터는 왜 parsing / structuring 단계에서부터 이미 문제가 생길까?

---

## 2. 이번 주 강의의 큰 흐름

이번 주는 **높은 관점에서 낮은 관점으로** 내려갑니다.

### 1단계. RAG가 없던 시점으로 돌아가기
- 초기 LLM이 왜 강력해 보였는지
- 동시에 왜 최신 정보 / 근거 / 정확성 문제가 바로 드러났는지
- 왜 재학습 대신 retrieval이라는 아이디어가 자연스럽게 나왔는지

### 2단계. RAG의 기원 보기
- REALM
- RAG
- parametric memory / non-parametric memory

### 3단계. Vanilla RAG baseline 이해하기
- 문서 수집
- chunking
- embedding
- indexing
- retrieval
- reranking
- prompt augmentation
- generation

### 4단계. Vanilla RAG의 실패 지점 보기
- chunking이 잘못되면 어떻게 되는가
- embedding quality가 왜 중요한가
- top-k를 하드코딩하면 왜 문제인가
- retrieval quality가 전체 답변 품질을 어떻게 끌어내리는가
- relevant context를 넣는 것과 많은 context를 넣는 것은 왜 다른가

### 5단계. long context 신화 반박하기
- context window가 길어지는 것과 retrieval이 불필요해지는 것은 다른 문제
- 긴 context는 **많이 넣는 능력**이지, **필요한 걸 잘 고르는 능력**과 동일하지 않음
- relevant information을 어디에 놓느냐도 여전히 중요함

### 6단계. Advanced / Agentic RAG로 넘어가기
- Self-RAG
- CRAG
- Adaptive-RAG
- Agentic RAG
- retrieval을 고정 단계가 아니라, agent loop 안의 행동으로 보기

### 7단계. GraphRAG를 두 갈래로 나누어 보기
- **Microsoft GraphRAG**: 문서에서 knowledge graph와 community summaries를 만들고, Global / Local / DRIFT / Basic search를 통해 corpus-level retrieval을 강화하는 접근
- **Neo4j GraphRAG**: graph database를 기반으로 vector, fulltext, traversal, global query, query template, Text2Cypher, agentic traversal까지 포함하는 graph-aware retrieval pattern과 tooling 생태계

### 8단계. Memory layer로 확장하기
- short-term / long-term
- semantic / episodic / procedural
- 언제 저장할 것인가
- 무엇을 저장하지 말아야 하는가
- hot path에서 바로 저장할 것인가, background에서 정리할 것인가

### 9단계. 현실 데이터와 운영 이슈 보기
- HWP / 표 / 문서 파싱 문제
- AI-friendly 문서 포맷의 중요성
- Markdown / JSON / CSV / SQL / Vector DB / Graph DB / document DB의 역할 차이
- retrieval quality, latency, cost, permission, evaluation, observability

---

## 3. 이번 주에서 특히 강조할 포인트

### 포인트 1. RAG는 “검색 기능”이 아니라 “context assembly”다
우리가 결국 하고 싶은 것은 LLM이 필요한 정보를 **적절한 시점에, 적절한 형식으로, 적절한 양만큼** 보게 만드는 것입니다.

### 포인트 2. Vanilla RAG는 끝난 기술이 아니라 baseline이다
최신 이름들을 이해하려면 오히려 Vanilla RAG를 제일 정확히 알아야 합니다.

### 포인트 3. long context가 길어져도 retrieval 문제는 사라지지 않는다
문제는 단순히 “많이 넣을 수 있느냐”가 아니라, **무엇이 지금 relevant한가를 어떻게 고를 것이냐**입니다.

### 포인트 4. GraphRAG는 하나의 고정된 단일 기법이 아니다
이번 주에는 같은 GraphRAG라는 말을 **Microsoft GraphRAG**와 **Neo4j GraphRAG**로 나누어 설명합니다.

- Microsoft GraphRAG는 문서 코퍼스를 계층적 community summary로 다루는 관점이 강하고,
- Neo4j GraphRAG는 graph database 위에서 relation-aware retrieval과 Text2Cypher 같은 실행형 질의를 포함하는 관점이 강합니다.

### 포인트 5. graph database는 만능이 아니다
관계 표현에는 강하지만,

- schema 설계
- entity resolution
- business key
- query cost
- traversal cost
- ingestion 비용

같은 문제가 여전히 존재합니다.

### 포인트 6. memory는 “저장소”보다 “쓰기 정책”이 더 중요하다
모든 걸 다 저장한다고 memory가 되는 게 아닙니다.

- 어떤 정보를 memory로 승격할지
- session에만 둘지
- user-level long-term으로 보낼지
- structured memory로 만들지
- graph memory로 연결할지

이 정책이 더 중요합니다.

### 포인트 7. retrieval 이전에 document structure가 먼저다
문서가 처음부터 AI가 읽기 좋은 구조로 저장되지 않으면, retrieval 이전 단계인 parsing / chunking / structuring부터 이미 문제가 생깁니다.

---

## 4. 이번 주 추천 자료

### 필수 읽기
1. REALM — https://arxiv.org/abs/2002.08909  
2. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks — https://arxiv.org/abs/2005.11401  
3. Lost in the Middle — https://arxiv.org/abs/2307.03172  
4. Microsoft GraphRAG docs — https://microsoft.github.io/graphrag/  
5. Neo4j What Is GraphRAG? — https://neo4j.com/blog/genai/what-is-graphrag/  
6. Neo4j GraphRAG Python docs — https://neo4j.com/docs/neo4j-graphrag-python/current/  
7. Neo4j Text2Cypher Guide — https://neo4j.com/blog/genai/text2cypher-guide/  
8. LangGraph Memory — https://docs.langchain.com/oss/python/langgraph/memory  
9. OpenAI Agents SDK Sessions — https://openai.github.io/openai-agents-python/sessions/  

### 선택 읽기
10. Self-RAG — https://arxiv.org/abs/2310.11511  
11. CRAG — https://arxiv.org/abs/2401.15884  
12. Adaptive-RAG — https://arxiv.org/abs/2403.14403  
13. GraphRAG paper — https://arxiv.org/abs/2404.16130  
14. Agentic RAG Survey — https://arxiv.org/abs/2501.09136  
15. RAG Evaluation Survey — https://arxiv.org/abs/2504.14891  
16. MemGPT — https://arxiv.org/abs/2310.08560  
17. Mem0 — https://arxiv.org/abs/2504.19413  
18. Contextual Retrieval — https://www.anthropic.com/news/contextual-retrieval  
19. Effective context engineering for AI agents — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents  
20. freeCodeCamp graph introduction — https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/  

---

## 5. 이번 주 수업이 끝나면 가져가면 좋은 것

이번 시간이 끝나면 최소한 아래를 설명할 수 있으면 좋습니다.

- retrieval이 왜 필요해졌는가
- RAG가 무엇을 해결하려는 구조였는가
- Vanilla RAG가 어떤 시퀀스로 동작하는가
- retrieval failure가 어디서 생기는가
- long context가 왜 RAG의 대체제가 아닌가
- agentic RAG가 retrieval을 어떻게 다시 정의하는가
- Microsoft GraphRAG와 Neo4j GraphRAG가 어떻게 다른가
- graph DB가 vector DB를 완전히 대체하는 게 아니라, 다른 문제를 푸는 도구라는 점
- memory layer가 왜 “기억”이 아니라 “선별적 기록과 재주입”의 문제인가
- 기업 데이터 환경에서는 retrieval 이전에 parsing / structuring이 왜 핵심 병목이 되는가

---

## 6. 이번 주를 보는 태도

이번 주는 “최신 기법 이름을 많이 외우는 시간”이 아닙니다.

오히려,

- baseline 구조를 정확히 이해하고,
- 그 baseline이 어디서 실패하는지 보고,
- 왜 그 실패를 보완하기 위해 새로운 구조들이 등장했는지 연결해서 보는 시간

입니다.

그래서 이번 주의 핵심은 다음 한 문장으로 다시 정리할 수 있습니다.

> **RAG와 memory는 모두 context engineering의 일부이며, 핵심은 LLM에게 무엇을 언제 어떤 형식으로 보여줄 것인가이다.**
