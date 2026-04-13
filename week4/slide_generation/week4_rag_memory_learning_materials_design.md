# [AI Agent Study] 4주차 발표/학습자료 설계안
## 주제: RAG / GraphRAG / Memory Layer
### 목적: 공지용 개요와 챕터별 학습자료를 분리하고, source 중심의 학습 노트를 체계적으로 만드는 설계

---

## 0. 이번 설계안의 목적

이번 주 자료는 **두 층**으로 나누어 만드는 것이 좋습니다.

### A. 공지용 / 노션 상단용 큰 틀 설명
역할은 다음과 같습니다.

- 이번 주에 무엇을 배우는지 한눈에 보여주기
- 이전 주차와 이번 주차를 연결해 주기
- 참가자들이 어떤 질문을 가지고 들어오면 좋은지 알려주기
- 수업의 큰 서사를 먼저 깔아주기

### B. 챕터별 실제 학습자료
역할은 다음과 같습니다.

- 발표자가 읽고 바로 설명할 수 있어야 함
- 참가자들이 사전/사후 학습에 사용할 수 있어야 함
- 단순 링크 모음이 아니라, **source가 실제로 무엇을 주장하는지** 정리되어 있어야 함
- 어떤 source를 왜 쓰는지, 수업에서는 어떻게 번역해서 말할지까지 포함해야 함

즉 이번 주는 **“한 장짜리 공지형 overview” + “챕터별 source-driven learning note”** 구조로 가는 게 맞습니다.

---

## 1. 이번 주 자료 구조 제안

최종 산출물은 아래 구조를 추천합니다.

### 1) 공지용 overview
- 파일 1개
- 노션 상단에 바로 붙일 수 있는 버전
- 목적: 이번 주 서사와 핵심 질문을 소개

### 2) 챕터별 학습자료
- 챕터별 md 파일 여러 개
- 각 파일은 하나의 논리 단위를 담당
- 목적: 발표용 / 복습용 / 자료실용

### 3) 선택 Appendix
- 한국 기업 사례 / 직무 / 추가 논문 / 영상 모음 / 실습 링크
- 수업 중 시간이 부족하면 appendix로 보내기 좋음

---

## 2. 이번 주 자료 제작 원칙

### 원칙 1. “용어 설명”보다 “문제 → 구조 → 한계 → 다음 구조” 흐름으로 쓴다
이번 주는 기술 이름이 많기 때문에, 이름 중심으로 쓰면 바로 산만해집니다.

그래서 모든 챕터는 아래 순서를 기본으로 잡습니다.

1. 어떤 문제가 있었는가
2. 그래서 어떤 구조가 나왔는가
3. 그 구조는 어떻게 동작하는가
4. 어디서 실패하는가
5. 그래서 다음 구조는 무엇인가

### 원칙 2. 한 챕터에는 하나의 중심 문장만 둔다
예를 들면:

- Ch1: retrieval은 재학습을 대체하려는 아이디어에서 출발했다
- Ch2: Vanilla RAG는 baseline이자 failure surface다
- Ch5: Microsoft GraphRAG와 Neo4j GraphRAG는 같은 이름이지만 설명 축이 다르다
- Ch7: memory는 저장소가 아니라 쓰기 정책이다

### 원칙 3. source는 “많이”보다 “층위가 다르게” 고른다
각 챕터는 보통 아래 세 층을 섞는 것이 좋습니다.

- **1차 source**: 논문, 공식 문서, 공식 spec
- **실무 source**: SDK/프레임워크 공식 가이드, vendor docs
- **보조 source**: 직관을 주는 글, freeCodeCamp, demo 영상, 쉬운 설명 자료

### 원칙 4. source 목록만 적지 말고, “이 source는 어떤 문장으로 말하는가”를 적는다
각 챕터는 반드시 아래 요소를 포함해야 합니다.

- 이 source가 문제를 어떻게 정의하는가
- 이 source가 제안하는 구조는 무엇인가
- 이 source가 강조하는 장점은 무엇인가
- 이 source가 암묵적으로 전제하는 것은 무엇인가
- 수업에서는 이걸 어떤 말로 번역해서 전달할 것인가

### 원칙 5. vendor source는 vendor framing임을 명시한다
특히 이번 주는 **GraphRAG**가 대표적입니다.

- Microsoft GraphRAG는 corpus summarization + hierarchical KG 관점이 강함
- Neo4j GraphRAG는 graph DB 기반 retrieval pattern + tooling 관점이 강함

같은 이름이더라도 “같은 정의”라고 말하면 안 됩니다.

### 원칙 6. 챕터마다 데모/예시 지점을 하나씩 만든다
모든 챕터에 데모가 필요한 건 아니지만, 적어도 “슬라이드에서 보여줄 그림/예시/비유”는 하나 있어야 합니다.

---

## 3. 챕터별 학습자료 공통 템플릿

각 챕터 md 파일은 아래 템플릿으로 통일하는 것을 추천합니다.

```markdown
# ChX. 챕터 제목
## 한 줄 핵심

## 0. 이 챕터를 왜 보는가
- 앞 챕터와의 연결
- 이번 챕터가 해결할 질문

## 1. 핵심 메시지
- 이번 챕터의 중심 문장 1~3개

## 2. 먼저 잡고 들어갈 문제의식
- 이 구조가 등장한 배경
- 당시 baseline의 한계

## 3. 핵심 source
### Source A. 제목 / 링크 / source type
- 이 source가 실제로 말하는 것
- 이 source가 강조하는 포인트
- 수업에서 어떻게 번역해서 말할 것인가

### Source B. 제목 / 링크 / source type
- 이 source가 실제로 말하는 것
- A와 어떻게 다른가
- 왜 같이 읽어야 하는가

## 4. 구조 설명
- 흐름도
- 단계별 설명
- 중요 용어 정리

## 5. 한계와 반론
- 이 구조가 깨지는 지점
- 과장하면 안 되는 부분

## 6. 슬라이드/데모 아이디어
- 그림
- 시퀀스
- 라이브 데모
- 질문 예시

## 7. 발표용 문장
- 실제 강의에서 바로 쓸 수 있는 문장 3~7개

## 8. 꼭 기억할 한 줄

## 9. 참고 링크
```

이 템플릿의 핵심은 **“source summary”와 “강의 번역”이 같이 들어간다**는 점입니다.

---

## 4. 챕터를 어떻게 나눌 것인가

이번 주는 아래 **8개 core chapter + 2개 appendix** 구조를 추천합니다.

---

# Core Chapter 설계

## Ch1. 왜 retrieval이 필요해졌는가
### 목표
- 초기 LLM의 한계를 retrieval 동기로 연결하기
- “재학습 대신 외부 context 주입”이라는 사고 전환 보여주기

### 핵심 질문
- 왜 최신 정보, 사실성, 내부 문서 문제가 바로 드러났는가?
- 왜 retrieval이 자연스러운 해결책이 되었는가?

### 핵심 source
- REALM — https://arxiv.org/abs/2002.08909
- RAG — https://arxiv.org/abs/2005.11401
- GPT-3 — https://arxiv.org/abs/2005.14165 (선택)

### source가 실제로 말하는 것
- **REALM**은 모델 파라미터 안에만 지식을 두는 대신, 외부 문서를 retrieve해서 더 modular하고 interpretable한 지식 사용을 지향한다.
- **RAG**는 parametric memory와 non-parametric memory를 결합하는 구조를 제안한다.
- **GPT-3**는 powerful few-shot behavior를 보여주지만, 여전히 외부 knowledge grounding 문제를 해결해 주지는 않는다.

### 수업에서의 번역
- “모델을 계속 다시 학습시키지 말고, 필요한 지식을 밖에서 가져와 붙이자.”
- “RAG는 지식 문제를 해결하는 구조적 타협안이다.”

### 예시/데모
- 초창기 ChatGPT 뉴스/대학가 반응을 opening hook으로 사용
- hallucination / 최신성 / 내부문서 부재 문제를 3줄로 제시

### 산출 파일명 제안
- `week4_ch01_why_retrieval.md`

---

## Ch2. Vanilla RAG baseline: 구조와 시퀀스
### 목표
- RAG를 추상적으로 말하지 않고, 실제 파이프라인으로 이해하게 만들기

### 핵심 질문
- 문서가 어떻게 indexing되는가?
- query time에는 어떤 순서로 context가 붙는가?

### 핵심 source
- RAG — https://arxiv.org/abs/2005.11401
- Contextual Retrieval — https://www.anthropic.com/news/contextual-retrieval
- OpenAI Function calling / Tools — https://developers.openai.com/api/docs/guides/function-calling / https://developers.openai.com/api/docs/guides/tools

### source가 실제로 말하는 것
- **RAG paper**는 외부 corpus retrieval + generation 결합 구조를 baseline으로 제시한다.
- **Contextual Retrieval**은 retrieval step 그 자체를 더 잘 만들기 위해 contextual embeddings / contextual BM25를 제안한다.
- **OpenAI tools/function calling docs**는 agent 시스템에서 retrieval 결과가 결국 model input/context로 돌아간다는 실무 관점을 제공한다.

### 수업에서의 번역
- “Vanilla RAG는 사실 search engine + context builder + generator의 조합이다.”
- “retrieval 품질은 generation 품질의 상한선을 정한다.”

### 예시/데모
- 문서 수집 → chunking → embedding → index → top-k → rerank → augmentation → answer 흐름도
- top-k=5 vs top-k=20의 감각적 차이 설명

### 산출 파일명 제안
- `week4_ch02_vanilla_rag_baseline.md`

---

## Ch3. Vanilla RAG failure surface와 long context 신화
### 목표
- 왜 baseline이 자주 깨지는지 명확히 보여주기
- “long context = no RAG”라는 오해를 반박하기

### 핵심 질문
- retrieval은 어디서 망가지는가?
- context window가 길어졌다고 relevant context selection 문제가 사라지는가?

### 핵심 source
- Lost in the Middle — https://arxiv.org/abs/2307.03172
- Contextual Retrieval — https://www.anthropic.com/news/contextual-retrieval
- Effective context engineering for AI agents — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

### source가 실제로 말하는 것
- **Lost in the Middle**은 중요한 정보가 context 중간에 있을 때 성능이 떨어지는 long-context failure를 보여준다.
- **Contextual Retrieval**은 retrieval failure를 줄이는 것이 downstream task에 직접적으로 중요하다고 말한다.
- **Effective context engineering**은 retrieval을 pre-inference static step으로만 보지 말고, just-in-time context 전략으로 확장할 수 있음을 시사한다.

### 수업에서의 번역
- “많이 넣는 것과 잘 고르는 것은 다르다.”
- “RAG는 context window 한계 때문에만 존재하는 게 아니라, relevance selection 때문에 계속 필요하다.”

### 예시/데모
- 책 전체를 넣는 것과 필요한 부분만 넣는 것을 비교하는 비유
- U-shape attention / lost-in-the-middle 그림을 간단히 설명

### 산출 파일명 제안
- `week4_ch03_rag_failures_long_context.md`

---

## Ch4. Static RAG에서 Agentic RAG로: Self-RAG / CRAG / Adaptive-RAG
### 목표
- “왜 최신 RAG는 agentic해졌는가”를 한 챕터로 정리하기

### 핵심 질문
- retrieval은 항상 필요한가?
- retrieval quality가 나쁘면 어떻게 보정할 수 있는가?
- query complexity에 따라 retrieval 전략을 달리할 수 있는가?

### 핵심 source
- Self-RAG — https://arxiv.org/abs/2310.11511
- CRAG — https://arxiv.org/abs/2401.15884
- Adaptive-RAG — https://arxiv.org/abs/2403.14403
- Agentic RAG survey — https://arxiv.org/abs/2501.09136

### source가 실제로 말하는 것
- **Self-RAG**는 retrieval과 generation, critique를 self-reflection 구조로 묶는다.
- **CRAG**는 retrieval quality evaluator를 두고 correction/fallback 전략을 쓴다.
- **Adaptive-RAG**는 query complexity에 따라 적절한 retrieval mode를 선택하려 한다.
- **Agentic RAG survey**는 static pipeline을 넘어 planning, tool use, reflection, multi-agent 구조까지 묶어 taxonomy를 제시한다.

### 수업에서의 번역
- “최근 RAG의 핵심은 retrieve-first 고정 파이프라인을 깨는 데 있다.”
- “retrieval을 하나의 고정 단계가 아니라 agent의 행동으로 보기 시작했다.”

### 예시/데모
- ReAct 패턴과 연결해서 설명
- “질문 재작성 → 검색 → 평가 → 재검색 → 답변” 루프를 그림으로 정리

### 산출 파일명 제안
- `week4_ch04_agentic_rag_evolution.md`

---

## Ch5. GraphRAG I: Microsoft GraphRAG
### 목표
- Microsoft GraphRAG를 하나의 독립된 family로 정확하게 설명하기

### 핵심 질문
- 이 접근은 어떤 질문에 강한가?
- 왜 plain chunk retrieval을 넘어 community summaries를 만드는가?

### 핵심 source
- Microsoft GraphRAG docs — https://microsoft.github.io/graphrag/
- GraphRAG paper — https://arxiv.org/abs/2404.16130
- Query overview — https://microsoft.github.io/graphrag/query/overview/

### source가 실제로 말하는 것
- Microsoft GraphRAG는 raw text에서 knowledge graph를 추출하고, community hierarchy와 community summaries를 만든 뒤 query에 활용하는 structured hierarchical RAG다.
- query mode는 Global / Local / DRIFT / Basic으로 구분된다.
- corpus-level holistic question에는 global/community summary 기반 접근이 필요하다는 문제의식을 가진다.

### 수업에서의 번역
- “Microsoft GraphRAG는 graph database 제품 얘기라기보다, document corpus를 구조화해서 더 좋은 retrieval을 하려는 문서-요약형 접근이다.”
- “이 챕터에서는 Global / Local / DRIFT / Basic 네 가지 모드를 꼭 분리해서 말한다.”

### 예시/데모
- local question vs global question 비교
- community summary 기반 map-reduce 그림

### 산출 파일명 제안
- `week4_ch05_microsoft_graphrag.md`

---

## Ch6. GraphRAG II: Neo4j GraphRAG / Text2Cypher / graph DB
### 목표
- 사용자가 말한 “Neo4j에서 얘기하는 GraphRAG”를 별도 챕터로 떼어 설명하기

### 핵심 질문
- graph database를 retrieval에 쓰면 무엇이 달라지는가?
- Text2Cypher는 어떤 식으로 self-query를 가능하게 하는가?
- graph DB는 vector DB의 대체인가, 보완재인가?

### 핵심 source
- Neo4j What Is GraphRAG? — https://neo4j.com/blog/genai/what-is-graphrag/
- Neo4j GraphRAG Python docs — https://neo4j.com/docs/neo4j-graphrag-python/current/
- Neo4j User Guide: RAG — https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html
- Neo4j Text2Cypher Guide — https://neo4j.com/blog/genai/text2cypher-guide/
- freeCodeCamp graph intro — https://www.freecodecamp.org/news/a-beginners-guide-to-graphs/

### source가 실제로 말하는 것
- **What Is GraphRAG?**는 GraphRAG를 vector/fulltext search, neighborhood traversal, path traversal, global query, query template, dynamic Cypher generation(Text2Cypher), agentic traversal 등을 포함하는 넓은 graph-aware retrieval pattern으로 설명한다.
- **Neo4j GraphRAG Python docs**는 실제 retriever를 vector, hybrid, hybrid-cypher, text2cypher, tools retriever 등으로 제공한다.
- **Text2Cypher guide**는 schema retrieval + Cypher execution을 MCP 도구로 연결하는 것이 가장 쉬운 구현 경로 중 하나라고 설명한다.
- **freeCodeCamp graph intro**는 node/edge, traversal, graph intuition을 초심자용으로 정리하는 보조 자료로 좋다.

### 수업에서의 번역
- “Neo4j 쪽 GraphRAG는 Microsoft GraphRAG와 다르게, graph DB 위에서 relation-aware retrieval과 query execution을 어떻게 하느냐에 더 가깝다.”
- “Text2Cypher는 LLM이 schema를 보고 Cypher를 만들고, DB가 결과를 반환하고, 그 결과를 다시 context로 넣는 self-query 패턴이다.”

### 예시/데모
- `What is GraphRAG?` 페이지의 retrieval pattern 그림
- Text2Cypher workflow 이미지
- Neo4j MCP server 연결 예시

### 산출 파일명 제안
- `week4_ch06_neo4j_graphrag_text2cypher.md`

---

## Ch7. 데이터베이스 관점: SQL / NoSQL / Vector / Graph
### 목표
- retrieval 문제를 DB/저장구조 관점으로 약하게 정리하기

### 핵심 질문
- 데이터는 어떤 구조로 저장되는가?
- query optimizer / index / schema / flexibility가 각각 어떤 trade-off를 가지는가?
- 왜 어떤 경우에는 SQL만으로도 충분한가?

### 핵심 source
- PostgreSQL JSON / JSONB docs — https://www.postgresql.org/docs/current/datatype-json.html
- MongoDB documents / `_id` docs — https://www.mongodb.com/docs/manual/core/document/
- Qdrant vector search docs — https://qdrant.tech/documentation/search/search/
- Neo4j graph database concepts — https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/
- Neo4j relational-to-graph modeling — https://neo4j.com/docs/getting-started/data-modeling/relational-to-graph-modeling/

### source가 실제로 말하는 것
- **PostgreSQL**은 `json`과 `jsonb`를 모두 제공하며, 관계형 DB 안에서도 semi-structured 데이터를 다룰 수 있다.
- **MongoDB**는 document 모델과 `_id` 기반 primary key 개념을 분명히 가진다.
- **Qdrant**는 similarity search가 vector search 엔진의 중심 문제라고 설명한다.
- **Neo4j docs**는 nodes / relationships / properties와 schema-optional 특성을 강조한다.

### 수업에서의 번역
- “이번 주는 DB 강의가 아니라, retrieval이 결국 저장구조와 query 방식의 문제이기도 하다는 걸 짚는 시간이다.”
- “vector DB는 semantic similarity에 강하고, graph DB는 relation traversal과 structure-aware query에 강하다.”
- “심하게 말하면, 경우에 따라서는 SQL + JSONB + 잘 짠 query만으로도 충분하다.”

### 예시/데모
- 같은 문제를 table / document / vector / graph로 각각 생각해 보는 그림
- optimizer, index, traversal 비용, schema 유무 비교

### 산출 파일명 제안
- `week4_ch07_database_views_for_rag.md`

---

## Ch8. Memory layer: 무엇을 언제 기억할 것인가
### 목표
- memory를 RAG의 연장선으로 정리하고, write policy 관점까지 연결하기

### 핵심 질문
- short-term / long-term의 차이는 무엇인가?
- semantic / episodic / procedural memory는 어떻게 구분할 수 있는가?
- memory는 언제 쓰고, 언제 쓰지 말아야 하는가?

### 핵심 source
- OpenAI Agents SDK Sessions — https://openai.github.io/openai-agents-python/sessions/
- LangGraph Memory — https://docs.langchain.com/oss/python/langgraph/memory
- LangGraph add-memory docs — https://docs.langchain.com/oss/python/langgraph/add-memory
- MemGPT — https://arxiv.org/abs/2310.08560
- Mem0 — https://arxiv.org/abs/2504.19413

### source가 실제로 말하는 것
- **OpenAI Agents SDK Sessions**는 session memory를 built-in conversation history layer로 제공한다.
- **LangGraph**는 short-term memory를 thread state, long-term memory를 namespace-scoped persistence로 다룬다.
- **MemGPT**는 context window 바깥으로 memory tier를 나누는 OS-inspired framing을 제안한다.
- **Mem0**는 salient information extraction, consolidation, retrieval, graph-based memory 같은 production memory 관점을 보여준다.

### 수업에서의 번역
- “memory는 RAG와 완전히 다른 게 아니라, 과거 상호작용을 대상으로 하는 retrieval layer라고 볼 수 있다.”
- “핵심은 저장소 선택이 아니라 write policy다.”
- “모든 대화를 그대로 저장하는 것과 중요한 사실을 memory로 승격하는 것은 완전히 다른 문제다.”

### 예시/데모
- session memory vs long-term memory vs user profile memory 비교
- hot path immediate write vs background summarization 그림

### 산출 파일명 제안
- `week4_ch08_memory_layer_policies.md`

---

# Appendix 설계

## Appendix A. 현실 데이터: HWP / 표 / Markdown / parsing
### 목표
- retrieval 이전 단계의 실무 병목을 보여주기

### 핵심 source
- 국가AI전략위 문서 체계 혁신 발표 — https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363
- HWP/표 파싱은 발표자 사례와 실무 도메인 예시를 함께 사용

### source가 실제로 말하는 것
- 국가AI전략위는 기존 한글 문서가 AI 학습/활용에 불편하고, Markdown 형식이 AI 친화적이라는 문제의식을 공개적으로 제시했다.

### 수업에서의 번역
- “retrieval 문제의 절반은 검색기가 아니라 문서 형식에서 시작된다.”
- “AI-friendly document format은 retrieval 이전 단계의 인프라다.”

### 산출 파일명 제안
- `week4_appendix_a_document_format_and_parsing.md`

---

## Appendix B. 최근 동향 / 평가 / 논문 스냅샷
### 목표
- 최근 RAG 연구 흐름을 과하게 디테일하지 않게 정리하기

### 핵심 source
- Agentic RAG survey — https://arxiv.org/abs/2501.09136
- RAG Evaluation survey — https://arxiv.org/abs/2504.14891
- Multimodal RAG survey — https://arxiv.org/abs/2504.08748
- TREC 2025 RAG Track overview — https://arxiv.org/abs/2603.09891
- Hierarchical / evidence curation examples: HiRAG, HiREC, BookRAG 등

### source가 실제로 말하는 것
- 최근 흐름은 단순 dense retrieval 경쟁이 아니라, agentic orchestration, hierarchical retrieval, multimodal grounding, evaluation, safety, efficiency 문제로 이동하고 있다.

### 수업에서의 번역
- “최근 RAG의 키워드는 더 큰 vector DB가 아니라, 더 선택적이고, 더 계층적이고, 더 평가 가능한 retrieval이다.”

### 산출 파일명 제안
- `week4_appendix_b_recent_rag_trends.md`

---

## 5. 제작 순서 제안

이번 주 자료는 아래 순서로 만드는 것이 효율적입니다.

### Step 1. 공지용 overview 먼저 고정
- 이번 주 전체 서사를 먼저 고정
- 이전 주차와 연결 문장을 확정
- GraphRAG를 두 갈래로 분리한다는 메시지를 여기서 먼저 밝힘

### Step 2. Core Chapter 1~3 먼저 작성
- Ch1 retrieval 동기
- Ch2 Vanilla RAG baseline
- Ch3 failure surface / long context

이 세 개가 baseline이기 때문에, 나머지 챕터의 해설 기준점이 됩니다.

### Step 3. GraphRAG 챕터를 두 개로 나누어 작성
- Ch5 Microsoft GraphRAG
- Ch6 Neo4j GraphRAG / Text2Cypher

이 둘을 합치면 학생들이 “GraphRAG가 뭐지?”에서 바로 헷갈리기 쉽습니다.

### Step 4. Memory chapter 작성
- Ch8 memory layer
- RAG와 memory를 분리하되, 둘 다 context engineering이라는 더 큰 축 아래에 놓기

### Step 5. DB / parsing / appendix 작성
- DB 관점
- HWP / Markdown / parsing
- recent trends / evaluation

---

## 6. 챕터별 작성 분량 가이드

### Core chapter
- 1,500 ~ 2,500자
- source 2~4개 중심
- 발표용 문장과 예시 포함

### Appendix
- 800 ~ 1,500자
- lecture note + resource bundle 느낌으로 작성

### 각 챕터의 필수 포함 요소
- 한 줄 핵심
- 왜 이 챕터가 필요한가
- source가 실제로 말하는 것
- 수업에서 어떻게 번역해서 말할 것인가
- 그림/데모 아이디어
- 반론 또는 한계 한 줄

---

## 7. 어떤 source를 어떤 용도로 쓸 것인가

### 1차 source
사용 목적: 정의, 원문 문제의식, canonical framing

- arXiv 논문
- 공식 문서
- 공식 SDK docs
- 공식 제품/프로토콜 문서

### 2차 source
사용 목적: 직관, 보조 설명, 데모 감각

- freeCodeCamp
- developer blog
- 영상 자료

### 주의할 점
- vendor blog는 useful하지만 definition의 유일한 근거로 쓰면 안 됨
- 같은 이름이라도 vendor별 framing이 다를 수 있음을 항상 표시
- 논문은 “논문이 주장하는 것”과 “실무에서 바로 쓰는 것”을 분리해서 써야 함

---

## 8. 이 설계의 핵심 메시지

이번 주 자료는 **“RAG란 무엇인가”를 설명하는 단일 문서**로 만들면 안 됩니다.

그렇게 되면 아래가 한 번에 섞입니다.

- retrieval의 역사
- vanilla pipeline
- failure analysis
- long context 논쟁
- agentic evolution
- Microsoft GraphRAG
- Neo4j GraphRAG
- graph DB / vector DB / SQL / NoSQL
- memory layer
- parsing / formatting / HWP / Markdown

이건 한 문서에 넣으면 반드시 흐려집니다.

그래서 이번 주는 아래처럼 분리하는 것이 가장 좋습니다.

1. **노션 상단 overview**: 이번 주 큰 그림과 질문을 소개  
2. **챕터별 학습자료**: source-driven explanation  
3. **appendix**: 현실 데이터 / 최근 동향 / 추가 자료  

---

## 9. 다음 단계

이 설계가 맞다면, 다음 작업은 아래 순서로 진행하면 됩니다.

1. `Ch1 ~ Ch3` 먼저 실제 md 학습자료로 작성  
2. `Ch5 ~ Ch6`을 분리해서 GraphRAG 두 갈래를 실제 본문으로 작성  
3. `Ch8` memory layer 챕터 작성  
4. `Appendix A/B` 작성  
5. 마지막에 전체를 노션 링크 구조에 맞게 정리  

즉, **이번 단계는 설계 고정**, 그 다음 단계는 **챕터별 실제 본문 생산**입니다.
