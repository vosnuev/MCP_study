# [AI Agent Study] 4주차 학습 노트

## 주제: RAG / GraphRAG / Memory Layer

### 부제: 왜 retrieval이 필요해졌고, memory는 언제/무엇을 저장해야 하는가

> 이번 주 한 줄 요약  
> **RAG는 외부 지식을 컨텍스트로 가져오는 장치이고, memory는 과거 상호작용과 상태를 컨텍스트로 다시 넣는 장치다.**

---

## 0. 노션 공지용 짧은 버전

이번 주에는 **RAG / GraphRAG / Memory Layer**를 다룹니다.  
지난 시간에 prompt engineering, context management, tool use를 이미 이야기했기 때문에, 이번 시간은 그 연장선에서 **"LLM에게 필요한 외부 정보를 어떻게 가져와서, 어떤 형식으로, 언제 넣을 것인가"**를 보는 시간입니다.
추가적으로, 이번 시간의 메인은 RAG에 초점이 맞춰져 있습니다. 분량 조절을 위해 memory 레이어에 대한 설명은 간단하게 진행할 예정이고, 좀 더 심화된 내용은 다음 iteration ( 6주차 ) 에 실제 case study 들과 같이 진행할 예정입니다.

이번 주 핵심 질문은 아래와 같습니다.

1. 왜 초기 LLM만으로는 최신 정보와 정확한 사실성을 보장하기 어려웠을까?
2. 왜 그래서 retrieval이 필요해졌을까?
3. Vanilla RAG는 정확히 어떤 순서로 동작할까?
4. Vanilla RAG는 어디서 깨지고, 왜 Self-RAG / CRAG / Adaptive-RAG / Agentic RAG / GraphRAG가 나왔을까?
5. Memory layer는 단순 채팅 로그가 아니라, 어떤 저장/검색 정책을 가져야 할까?

이번 시간에는 특히 아래를 같이 봅니다.

- REALM, RAG 논문이 말하는 **parametric memory / non-parametric memory**
- **Vanilla RAG 파이프라인**과 실패 지점
- **long context가 길어져도 RAG가 안 사라지는 이유**
- **GraphRAG / Text2Cypher / graph database**가 필요한 상황
- **short-term / long-term / semantic / episodic / procedural memory**
- 현업에서 실제로 문제 되는 **문서 포맷, 파싱, 데이터 구조, 권한, 평가** 이슈

---

## 1. 이번 주 학습 목표

이번 주가 끝나면 최소한 아래를 설명할 수 있어야 합니다.

1. **왜 retrieval을 생각하게 되었는가**
2. **REALM과 RAG가 각각 어떤 문제의식에서 나왔는가**
3. **Vanilla RAG의 전체 시퀀스**
4. **chunking / embedding / indexing / top-k / reranking / augmentation 중 어디서 문제가 나는가**
5. **Agentic RAG와 GraphRAG가 왜 등장했는가**
6. **왜 long context가 길어졌다고 RAG가 사라지지 않는가**
7. **memory layer는 무엇을 언제 저장해야 하는가**
8. **SQL / document / vector / graph를 어떤 문제 기준으로 구분해서 봐야 하는가**

---

## 2. 지난 주차와의 연결

지난 주차에서 이미 강조한 메시지는 이거였습니다.

- prompt engineering은 context engineering의 일부다
- tool use도 결국 context를 동적으로 넣는 장치다
- agent는 마법이 아니라, **모델 출력 + runtime 실행 + context management + tool integration**의 조합이다

이번 주는 여기서 한 단계 더 내려갑니다.

즉,

- prompt는 **직접 쓰는 context**
- tool result는 **실행해서 가져오는 context**
- RAG는 **외부 문서를 검색해서 넣는 context**
- memory는 **과거 상호작용과 상태를 다시 넣는 context**

라는 식으로 하나의 축으로 정리하는 것이 핵심입니다.

---

## 3. 이번 주 추천 학습 순서

이번 주는 자료가 많아서, 아래 순서대로 읽는 것이 가장 좋습니다.

### 가장 먼저 읽을 것

1. [REALM: Retrieval-Augmented Language Model Pre-Training](https://arxiv.org/abs/2002.08909)
2. [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
3. [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
4. [Microsoft GraphRAG Overview](https://microsoft.github.io/graphrag/)
5. [LangGraph Memory Overview](https://docs.langchain.com/oss/python/langgraph/memory)

### 그다음 읽을 것

8. [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511)
9. [Corrective Retrieval Augmented Generation (CRAG)](https://arxiv.org/abs/2401.15884)
10. [Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity](https://arxiv.org/abs/2403.14403)
11. [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)
12. [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560)

### 실습/도구 감각용 자료

- [Neo4j GraphRAG Python docs](https://neo4j.com/docs/neo4j-graphrag-python/current/)
- [Neo4j RAG User Guide](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html)
- [Neo4j Text2Cypher Guide](https://neo4j.com/blog/genai/text2cypher-guide/)
- [OpenAI Function Calling Guide](https://developers.openai.com/api/docs/guides/function-calling)
- [OpenAI Using Tools Guide](https://developers.openai.com/api/docs/guides/tools)
- [OpenAI Agents SDK Sessions](https://openai.github.io/openai-agents-python/sessions/)
- [Anthropic Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)

---

## 4. 이번 주 전체 수업 흐름

이번 주는 아래 순서로 내려가는 것이 가장 자연스럽습니다.

### 1단계. RAG가 없던 시점으로 돌아가기

- LLM은 왜 외부 정보가 필요했는가
- 왜 재학습 대신 retrieval이 떠올랐는가

### 2단계. RAG의 기원

- REALM
- RAG
- parametric memory / non-parametric memory

### 3단계. Vanilla RAG를 구조적으로 이해하기

- indexing pipeline
- query-time pipeline
- prompt augmentation

### 4단계. Vanilla RAG의 실패 지점 보기

- chunking
- embedding
- top-k
- reranking
- prompt placement
- long context 신화

### 5단계. Advanced / Agentic RAG로 넘어가기

- Self-RAG
- CRAG
- Adaptive-RAG
- Agentic RAG

### 6단계. GraphRAG와 Text2Cypher 보기

- vector only retrieval의 한계
- entity / relation / community
- graph DB / schema-aware querying

### 7단계. Memory layer로 확장하기

- short-term / long-term
- semantic / episodic / procedural
- 언제 저장할 것인가

### 8단계. 현실 데이터와 운영 문제 보기

- HWP / 표 / 비정형 문서
- AI-friendly 문서 포맷
- data modeling / storage / permission / evaluation

---

## 5. 왜 retrieval이 필요해졌는가

### 가장 단순한 문제의식

초기 LLM은 사람들에게 아주 강한 인상을 줬습니다.  
말을 잘하고, 설명도 그럴듯하고, 자연스럽게 대화도 됩니다.

그런데 실제로는 아래 문제가 바로 드러났습니다.

- 최신 정보를 정확히 모른다
- 근거를 제시하기 어렵다
- 사실처럼 말하지만 틀릴 수 있다
- 기업 내부 문서나 사설 데이터는 기본적으로 모른다
- 새로운 정보를 반영하려면 재학습 비용이 너무 크다

그래서 나온 생각이 이겁니다.

> **모델을 자꾸 다시 학습시키지 말고, 필요한 정보를 바깥에서 가져와서 붙이면 되지 않을까?**

이게 retrieval의 출발점입니다.

### 이 파트에서 같이 묶어주면 좋은 배경 자료

- [GPT-3: Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)
- [ReAct](https://arxiv.org/abs/2210.03629)
- [Toolformer](https://arxiv.org/abs/2302.04761)

이 자료들을 같이 보는 이유는, retrieval의 발전사가 단순 검색 기법의 발전사가 아니라 **LLM이 reasoning과 action을 어떻게 배우고 확장해 왔는지의 역사**이기도 하기 때문입니다.

---

## 6. RAG의 기원: REALM → RAG

## 6-1. REALM

REALM의 핵심 문제의식은 이겁니다.

- 모델 파라미터 안에 모든 지식을 넣는 방식 ( 학습 시에 )은 비효율적이다
- 지식을 더 **modular**하고 **interpretable**하게 다루고 싶다
- 그래서 외부 문서를 retrieve해서 사용하자

읽기:  
[REALM: Retrieval-Augmented Language Model Pre-Training](https://arxiv.org/abs/2002.08909)

## 6-2. RAG

Lewis et al.의 RAG 논문은 이 구조를 더 널리 알려준 canonical paper입니다.

핵심 문장은 아래처럼 이해하면 됩니다.

- **parametric memory** = 모델 가중치 내부에 저장된 지식
- **non-parametric memory** = 외부 문서 코퍼스 + dense index
- LLM은 읽고 생성하는 역할을 맡고, 지식은 바깥에서 가져와 붙인다

읽기:  
[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)

### 수업에서 꼭 말해줄 것

> RAG는 “모델이 다 기억하게 하자”가 아니라  
> **“모델은 읽는 법과 답하는 법을 알고, 지식은 바깥에서 가져오자”**는 설계다.

---

## 7. Vanilla RAG를 진짜로 이해하기

RAG를 공부할 때 가장 중요한 건 최신 기법 이름을 외우는 게 아니라, **Vanilla RAG의 baseline 구조를 정확히 이해하는 것**입니다.

이유는 간단합니다.

> Vanilla RAG를 알아야 어디서 실패하는지, 그리고 다음 기법들이 무엇을 해결하려고 했는지 볼 수 있습니다.

## 7-1. Vanilla RAG의 전체 구조

### 오프라인 인덱싱 단계

문서 수집  
→ chunking  
→ embedding  
→ vector index 생성

### 온라인 질의 단계

사용자 질문  
→ query embedding  
→ top-k retrieval  
→ (optional) rerank  
→ prompt augmentation  
→ LLM generation

## 7-2. Vanilla RAG 시퀀스

```text
[Offline]
Documents
  -> Chunk
  -> Embed
  -> Index

[Online]
User Query
  -> Embed Query
  -> Retrieve Top-K Chunks
  -> (Optional) Re-rank
  -> Build Prompt with Retrieved Context
  -> LLM Generates Answer
```

## 7-3. 바닐라 RAG를 설명할 때 쓰기 좋은 예시

### 예시 시나리오

사내 정책 문서가 있다고 합시다.

- 문서 A: 재택근무 규정
- 문서 B: 해외 출장 / 해외 체류 규정
- 문서 C: 보안 정책

사용자 질문은 이겁니다.

> “재택근무 중 장기 해외 체류가 가능한가요?”

### RAG가 없을 때

모델은 내부 파라미터 기억에 의존합니다.  
그래서 일반론을 말할 수는 있어도, **우리 조직의 실제 규정**은 모릅니다.

### RAG가 있을 때

1. 질문을 임베딩합니다.
2. 질문과 가장 유사한 chunk들을 벡터 검색으로 찾습니다.
3. 예를 들면 아래가 들어옵니다.
   - chunk 1: “해외 체류 30일 초과 시 부서장 승인 필요”
   - chunk 2: “보안 등급이 높은 프로젝트는 해외 접속 제한”
   - chunk 3: “재택근무는 승인된 장소에서만 가능”
4. 이 chunk들을 prompt에 넣습니다.
5. LLM은 **자기 지식이 아니라 검색된 정책 문맥**을 바탕으로 답합니다.

### Prompt augmentation 예시

```text
System:
You are an assistant answering strictly from the retrieved company documents.
If the evidence is insufficient, say so explicitly.

User Question:
재택근무 중 장기 해외 체류가 가능한가요?

Retrieved Context:
[1] 해외 체류 30일 초과 시 부서장 승인 필요
[2] 보안 등급이 높은 프로젝트는 해외 접속 제한
[3] 재택근무는 승인된 장소에서만 가능

Answer:
```

---

## 8. Vanilla RAG는 어디서 깨지는가

Vanilla RAG를 그냥 “기본형”으로 넘기면 안 됩니다.  
오히려 여기서 **실패 표면(failure surface)**을 하나씩 해부하는 게 이번 주의 핵심입니다.

## 8-1. Chunking 문제

문맥이 잘리는 순간 retrieval 품질이 깨집니다.

### 나쁜 chunking 예시

원문:

> “장기 해외 체류 중 재택근무는 원칙적으로 제한되며, 30일 이상 체류 시 부서장 승인과 정보보안 검토가 필요하다.”

chunk A:

> “장기 해외 체류 중 재택근무는 원칙적으로 제한되며 …”

chunk B:

> “… 30일 이상 체류 시 부서장 승인과 정보보안 검토가 필요하다.”

질문이 “해외 체류 가능?”일 때 chunk A만 잡히면  
**제한 조건과 승인 조건이 분리되어** 답변이 부정확해질 수 있습니다.

### 여기서 수업 포인트

- chunk가 너무 작으면 의미가 찢어진다
- chunk가 너무 크면 잡음이 많아진다
- overlap이 왜 필요한지 설명해줄 수 있다

## 8-2. Embedding 문제

같은 문서를 넣어도 어떤 embedding 모델을 쓰느냐에 따라 retrieval 품질이 달라집니다.

핵심 포인트는 이겁니다.

- lexical similarity만 잘 보는 경우가 있다
- semantic similarity를 더 잘 보는 경우가 있다
- 도메인 특화 용어가 많은 환경에서는 일반 임베딩이 약할 수 있다
- 멀티모달일 경우 텍스트만으로는 부족할 수 있다

참고:

- [Anthropic Embeddings Guide](https://docs.anthropic.com/en/docs/build-with-claude/embeddings)
- [Neo4j Embeddings & Vector Indexes Tutorial](https://neo4j.com/docs/genai/tutorials/current/embeddings-vector-indexes/)
- [Milvus Embedding Overview](https://milvus.io/docs/embeddings.md)

## 8-3. Index / ANN / top-k 문제

retriever가 top-k를 가져올 때도 문제가 납니다.

- k가 너무 작으면 recall이 낮다
- k가 너무 크면 noise가 증가한다
- 근사 최근접 탐색(ANN)은 빠르지만 완전 탐색과 다르다
- 하드코딩된 k는 질문 난이도 차이를 반영하지 못한다

이 지점에서 later methods가 등장합니다.

## 8-4. Reranking 부재

top-k retrieval만으로는 유사도가 높은 chunk가 진짜로 답변에 유용한 evidence가 아닐 수 있습니다.  
그래서 dense retrieval 뒤에 reranker를 두는 경우가 많습니다.

참고:

- [Anthropic Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)

## 8-5. Prompt augmentation 문제

retrieved chunk를 가져왔다고 끝이 아닙니다.

- 어디에 넣을 것인가
- 어떤 순서로 넣을 것인가
- 원문 그대로 넣을 것인가, 요약해서 넣을 것인가
- citation 형태로 넣을 것인가
- tool result처럼 구조화해서 넣을 것인가

이 역시 context engineering 문제입니다.

## 8-6. Long context 신화

요즘 자주 나오는 말이 이겁니다.

> “이제 context window 길어졌으니 RAG 필요 없는 거 아냐?”

이건 수업에서 꼭 반박해줘야 하는 주장입니다.

### 왜 틀렸는가

1. **길게 넣는 것과 relevant하게 고르는 것은 다른 문제**입니다.
2. context가 길어질수록 noise가 늘어납니다.
3. 모델은 긴 context를 완벽하게 쓰지 못합니다.
4. provenance, freshness, cost, latency 문제는 여전히 남습니다.

가장 유명한 참고 자료:

- [Lost in the Middle](https://arxiv.org/abs/2307.03172)

Anthropic 쪽 자료도 같이 보면 좋습니다.

- [Contextual Retrieval in AI Systems](https://www.anthropic.com/news/contextual-retrieval)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

### 수업용 한 줄

> RAG는 토큰 제한 때문에만 필요한 게 아니라,  
> **무엇이 지금 relevant한지 고르는 문제**라서 필요합니다.

---

## 9. Vanilla 이후: 왜 더 진화된 RAG가 나왔는가

여기서부터는 “최신 기법 이름 나열”이 아니라, **각 기법이 Vanilla RAG의 어떤 실패를 해결하려고 나왔는지**에 집중하면 됩니다.

## 9-1. ReAct와 Toolformer를 먼저 깔아두기

Self-RAG나 Agentic RAG를 바로 설명하면 학생들이 “왜 retrieval이 행동처럼 다뤄지는지” 감을 못 잡을 수 있습니다.

그래서 먼저 이 두 자료를 연결해두면 좋습니다.

- [ReAct](https://arxiv.org/abs/2210.03629)
- [Toolformer](https://arxiv.org/abs/2302.04761)

### 이 둘이 주는 감각

- ReAct: reasoning과 action을 번갈아 수행한다
- Toolformer: 언제 도구를 부를지, 어떤 인자를 넣을지를 모델 행동의 일부로 본다

이 배경이 있어야 이후의 **retrieve / critique / retry / rewrite**가 자연스럽습니다.

## 9-2. Self-RAG

읽기:  
[Self-RAG](https://arxiv.org/abs/2310.11511)

### 해결하려는 문제

- retrieval이 항상 필요한 것은 아니다
- retrieval 결과가 항상 좋은 것도 아니다
- 고정된 top-k를 무조건 넣는 방식은 비효율적이다

### 핵심 아이디어

- 필요할 때만 retrieve한다
- 생성 결과와 retrieval 결과를 self-reflection으로 비판한다
- retrieval 여부 자체를 더 동적으로 만든다

## 9-3. CRAG

읽기:  
[CRAG](https://arxiv.org/abs/2401.15884)

### 해결하려는 문제

- retriever가 잘못 가져오면 generation도 같이 망가진다

### 핵심 아이디어

- lightweight retrieval evaluator로 검색 품질을 먼저 평가한다
- 검색 결과가 별로면 corrective action을 한다
- 필요하면 web search 같은 다른 source를 붙인다

## 9-4. Adaptive-RAG

읽기:  
[Adaptive-RAG](https://arxiv.org/abs/2403.14403)

### 해결하려는 문제

- 질문마다 retrieval 필요성이 다르다
- 쉬운 질문까지 무겁게 처리하면 비용 낭비다
- 복잡한 multi-hop 질문을 single-step retrieval로 처리하면 부족하다

### 핵심 아이디어

- 질문 복잡도에 따라 retrieval strategy를 바꾼다

## 9-5. Agentic RAG

Agentic RAG는 딱 하나의 논문 이름이라기보다, **retrieval을 agent loop 안의 행동으로 보는 설계 패턴**으로 설명하는 편이 좋습니다.

### 고정형 RAG

질문 1번  
→ retrieval 1번  
→ generation 1번

### agentic RAG

질문 1번  
→ retrieve  
→ 결과를 보고 query rewrite  
→ 다른 retriever 호출  
→ 부족하면 web/tool/DB 추가 호출  
→ 중간 결과 점검  
→ final answer

### 수업용 한 줄

> Agentic RAG는 retrieval을 정적인 preprocessing 단계가 아니라  
> **에이전트가 상황을 보고 선택하는 행동**으로 본다.

---

## 10. GraphRAG는 왜 필요한가

GraphRAG는 “그래프가 멋있어서”가 아니라, **vector similarity만으로는 잘 안 풀리는 retrieval 문제가 있기 때문에** 등장했습니다.

## 10-1. Vector-only RAG의 한계

vector 검색은 아래에 강합니다.

- 의미적으로 비슷한 문장 찾기
- FAQ 성 질문
- 문서 내 국소적 사실 찾기

하지만 아래엔 약할 수 있습니다.

- 문서 전체를 아우르는 전역 질문
- entity와 relation을 따라가야 하는 질문
- “이 사람과 저 조직은 어떤 관계인가?” 같은 연결형 질문
- 다중 문서에 흩어진 단서를 합쳐야 하는 질문

이 문제를 아주 잘 설명하는 자료:

- [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)
- [Microsoft GraphRAG Overview](https://microsoft.github.io/graphrag/)

## 10-2. GraphRAG의 기본 아이디어

raw text  
→ text units  
→ entity / relation extraction  
→ knowledge graph 구성  
→ community detection / hierarchy  
→ community summaries 생성  
→ 질의 시 local/global/drift/basic 모드로 retrieval

## 10-3. GraphRAG indexing 흐름

```text
Documents
  -> Text Units
  -> Entity / Relationship Extraction
  -> Knowledge Graph
  -> Community Hierarchy
  -> Community Reports / Summaries
  -> Query Engine(Local / Global / DRIFT / Basic)
```

참고:

- [GraphRAG Dataflow](https://microsoft.github.io/graphrag/index/default_dataflow/)
- [GraphRAG Query Overview](https://microsoft.github.io/graphrag/query/overview/)

## 10-4. Query 모드 정리

### Basic Search

기본 top-k vector RAG에 가까운 baseline입니다.

### Local Search

특정 entity 중심 질문에 적합합니다.

읽기:

- [Local Search](https://microsoft.github.io/graphrag/query/local_search/)

### Global Search

코퍼스 전체를 묻는 holistic question에 적합합니다.

읽기:

- [Global Search](https://microsoft.github.io/graphrag/query/global_search/)

### DRIFT Search

local과 global을 섞어서, community 정보를 포함한 더 넓은 출발점에서 검색합니다.

읽기:

- [DRIFT Search](https://microsoft.github.io/graphrag/query/drift_search/)

### 수업용 설명 문장

- Basic = “일반 vector RAG”
- Local = “특정 entity를 파고드는 graph-aware retrieval”
- Global = “문서 전체를 요약/종합하는 graph-aware retrieval”
- DRIFT = “local + global의 하이브리드 탐색”

---

## 11. Graph DB는 벡터 DB를 대체하는가?

대체라기보다는 **문제 분담**에 가깝습니다.

## 11-1. 벡터 검색이 잘하는 것

- semantic similarity
- 빠른 top-k retrieval
- 문장/문단 수준의 유사도 기반 검색

참고:

- [Qdrant: Understanding Vector Search](https://qdrant.tech/documentation/overview/vector-search/)
- [Milvus Overview](https://milvus.io/docs/overview.md)

## 11-2. 그래프 DB가 잘하는 것

- entity / relation 표현
- 연결 구조 탐색
- multi-hop traversal
- schema-aware querying
- explanation 가능한 relation path

참고:

- [Neo4j Graph Database Concepts](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/)
- [Neo4j What is a Graph Database?](https://neo4j.com/docs/getting-started/graph-database/)
- [Neo4j Vector Indexes](https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/)

### 수업용 한 줄

> 벡터는 “비슷한 것”을 찾는 데 강하고,  
> 그래프는 “연결된 것”을 따라가는 데 강합니다.

---

## 12. Text2Cypher를 왜 넣어야 하는가

네가 수업에서 꼭 넣고 싶어 한 포인트가 바로 이 부분입니다.

즉,

> AI agent가 DB schema를 보고, 자연어를 query로 바꿔서, DB 결과를 다시 받아와 답한다.

이 구조는 학생들에게 **"LLM이 문장을 생성하는 것"에서 끝나는 게 아니라, 실제 structured backend와 상호작용할 수 있다**는 감각을 줍니다.

## 12-1. Text2Cypher 시퀀스

```text
User Question
  -> Retrieve Graph Schema
  -> LLM Generates Cypher
  -> Runtime Validates / Executes Query
  -> Neo4j Returns Records
  -> Records are formatted as context
  -> LLM Generates Final Answer
```

## 12-2. 예시 질문

> “영화 그래프에서 톰 행크스와 함께 출연한 배우는 누구야?”

이 경우 LLM이 schema를 알고 있으면 Cypher를 만들 수 있습니다.

예를 들면 이런 흐름입니다.

1. schema를 읽는다
2. `(:Person)-[:ACTED_IN]->(:Movie)` 같은 관계를 본다
3. 자연어 질문을 Cypher로 변환한다
4. 결과를 받아서 다시 자연어 답변을 만든다

## 12-3. 공식 자료

- [Neo4j GraphRAG Python docs](https://neo4j.com/docs/neo4j-graphrag-python/current/)
- [Neo4j Text2Cypher Guide](https://neo4j.com/blog/genai/text2cypher-guide/)
- [Neo4j RAG User Guide](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html)
- [Neo4j MCP Integration](https://neo4j.com/developer/genai-ecosystem/model-context-protocol-mcp/)

---

## 13. 온톨로지 / 문서 세계의 PK-FK 부재 / entity resolution

이 파트는 네가 꼭 넣고 싶어 한 한국적 맥락입니다.

관계형 DB에서는 보통 primary key / foreign key로 연결이 명확합니다.  
그런데 실제 문서 세계에서는 보통 그렇지 않습니다.

예를 들면 같은 기관도 이렇게 흩어집니다.

- 국토교통부
- 국토부
- Ministry of Land, Infrastructure and Transport
- MLIT

이렇게 되면 문서끼리 연결이 자동으로 되지 않습니다.

그래서 여기서 등장하는 게

- ontology
- knowledge model
- entity resolution
- knowledge graph

입니다.

## 13-1. 중앙대 김학래 교수 자료

공식 소개:

- [중앙대학교 문헌정보학과 교수소개](https://lis.cau.ac.kr/01_info/info_03a.php)
- [중앙대학교 사회과학대학 문헌정보학과](https://society.cau.ac.kr/class/sub04.asp)

관련 논문:

- [디지털 기록의 상호운용을 위한 지식그래프의 평가](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003019154)
- [기관 정보의 의미적 연계를 위한 지식모델 설계와 지식그래프 구축](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003132524)

### 이 파트에서 던지면 좋은 질문

- 문서 세계에서 “같은 엔티티”를 어떻게 알아볼 것인가?
- 표기가 다른 기관명을 어떻게 하나의 노드로 묶을 것인가?
- 관계가 없는 문서를 어떻게 semantic link로 연결할 것인가?

## 13-2. 그래프가 모든 걸 해결하지는 않는다

이건 반드시 같이 말해줘야 합니다.

그래프를 만들었다고 자동으로 해결되는 게 아닙니다.

실제로는 아래가 남습니다.

- entity resolution
- deduplication
- logical/business key 설계
- schema drift
- 운영 중 update governance

읽기:

- [Neo4j: The role of elementIds and key properties](https://neo4j.com/docs/cdc/current/procedures/elementids-key-properties/)
- [Neo4j: What is Entity Resolution?](https://neo4j.com/blog/graph-database/what-is-entity-resolution/)
- [Neo4j Entity Resolved Knowledge Graphs](https://neo4j.com/blog/developer/entity-resolved-knowledge-graphs/)

### 수업용 한 줄

> 그래프는 문서 세계의 PK/FK 부재를 보정하는 데 강하지만,  
> **business key와 entity resolution 비용이 사라지는 것은 아니다.**

---

## 14. Memory layer는 무엇인가

이번 주차에서 가장 중요한 두 번째 축입니다.

RAG가 외부 문서를 가져오는 retrieval이라면,  
memory는 **과거 상호작용과 상태를 다시 가져오는 retrieval**입니다.

즉, memory도 넓게 보면 retrieval system입니다.

## 14-1. 아주 단순한 정의

- RAG = 외부 지식 검색
- memory = 과거 대화 / 사용자 상태 / 프로젝트 상태 검색

## 14-2. 왜 memory가 필요한가

- 사용자의 선호를 계속 기억해야 한다
- 장기 작업의 상태를 이어가야 한다
- session이 끊겨도 중요한 사실은 남아야 한다
- context window가 유한하므로 전부 들고 있을 수 없다

## 14-3. memory의 계층

### Short-term / Session memory

현재 대화나 현재 작업 안에서만 유지되는 working context

### Long-term memory

세션을 넘어 계속 유지되는 정보

LangGraph / LangMem 쪽에서 자주 쓰는 구분:

- **semantic memory**: 사실, 선호, 설정
- **episodic memory**: 어떤 상황에서 무엇을 했는지에 대한 경험
- **procedural memory**: 어떻게 행동해야 하는지에 대한 규칙 / 절차

읽기:

- [LangGraph Memory Overview](https://docs.langchain.com/oss/python/langgraph/memory)
- [LangMem Conceptual Guide](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)
- [OpenAI Agents SDK Sessions](https://openai.github.io/openai-agents-python/sessions/)

## 14-4. memory write 시퀀스

```text
Conversation / Task State
  -> Detect memory-worthy information
  -> Normalize / Summarize / Structure it
  -> Store to memory backend
  -> Future turn retrieves relevant memories
  -> Inject retrieved memories back into context
```

## 14-5. Memory의 종류를 예시로 보면 더 쉽다

### semantic memory 예시

- “사용자는 파이썬 예시를 선호한다”
- “사용자 조직의 기본 문서 포맷은 Markdown이다”
- “현재 프로젝트는 Neo4j + LangGraph 조합을 사용한다”

### episodic memory 예시

- “지난주에 Text2Cypher 데모를 했는데 schema ambiguity가 문제였다”
- “지난 회의에서 메모리 write를 background 방식으로 바꾸기로 했다”

### procedural memory 예시

- “문서형 지식베이스는 먼저 parse → chunk → embed → eval 순서로 처리한다”
- “DB query 계열은 read-only policy부터 적용한다”

## 14-6. 가장 중요한 질문: 언제 저장할 것인가

이 부분이 사실 memory layer의 핵심입니다.

### 바로 저장해도 되는 것

- 반복적으로 등장하는 사용자 선호
- 장기 프로젝트에 지속적으로 영향을 주는 사실
- 미래 turn에서도 거의 확실히 다시 필요할 정보
- 조직/시스템의 stable rule

### 조건부로 저장할 것

- 한 번 말했지만 장기적으로 중요할 수도 있는 사실
- 아직 검증이 덜 된 계획
- 현재 작업이 길게 이어질 때 필요한 중간 상태

### 저장하면 안 되는 것에 가까운 것

- 일회성 요청
- 이미 끝난 짧은 task의 임시 상태
- noisy한 잡담
- 검증되지 않은 추측
- 민감 정보나 비밀값

## 14-7. hot path vs background

memory write 정책을 설명할 때 이 구분이 아주 좋습니다.

### hot path

대화 중에 에이전트가 스스로 “이건 기억해야겠다”고 판단해 바로 저장

장점:

- 즉시 반영된다
- 다음 turn부터 바로 쓸 수 있다

단점:

- 지연 시간이 늘어난다
- 에이전트가 기억할지 말지까지 동시에 판단해야 해서 복잡하다

### background

대화 후 별도 프로세스가 memory-worthy 정보를 추출해 저장

장점:

- 사용자 응답 속도를 덜 해친다
- 더 정교한 후처리가 가능하다

단점:

- 즉시 반영되지 않을 수 있다
- memory consolidation 파이프라인이 별도로 필요하다

읽기:

- [LangGraph Memory Overview: hot path vs background](https://docs.langchain.com/oss/python/langgraph/memory)
- [LangMem Hot Path Quickstart](https://langchain-ai.github.io/langmem/hot_path_quickstart/)
- [LangMem Background Quickstart](https://langchain-ai.github.io/langmem/background_quickstart/)

## 14-8. 실제 프레임워크 예시

- [OpenAI Agents SDK Sessions](https://openai.github.io/openai-agents-python/sessions/)
- [LangGraph Memory Overview](https://docs.langchain.com/oss/python/langgraph/memory)
- [LangMem](https://langchain-ai.github.io/langmem/)
- [Mem0 Memory Types](https://docs.mem0.ai/core-concepts/memory-types)
- [Mem0 Graph Memory](https://docs.mem0.ai/open-source/features/graph-memory)
- [MemGPT](https://arxiv.org/abs/2310.08560)

## 14-9. MCP 기반 memory server도 같이 볼 수 있다

사용자가 언급한 MCP memory server는 이 주차와 연결하기 좋습니다.

- [MCP Example Servers](https://modelcontextprotocol.io/examples)
- [Official memory server repo path](https://github.com/modelcontextprotocol/servers/tree/main/src/memory)
- [NPM package: @modelcontextprotocol/server-memory](https://www.npmjs.com/package/%40modelcontextprotocol/server-memory)

### 여기서 수업 포인트

memory도 결국

- 쓰기(write)
- 검색(retrieve)
- 정리(consolidate)
- 다시 넣기(reinject)

를 가진다는 점입니다.

즉, memory layer는 “기억력”이 아니라 **저장 정책 + retrieval 정책 + context reinjection 정책**입니다.

---

## 15. 데이터 저장소는 어떻게 볼 것인가

이번 주차에서는 DB를 깊게 파기보다, **문제 기준으로 구분하는 감각**만 잡으면 충분합니다.

## 15-1. 관계형 DB

장점:

- 명확한 schema
- transaction / integrity
- 운영 데이터 저장에 강함

언제 쓰나:

- 업무 시스템의 canonical truth
- structured entity와 상태 관리

## 15-2. 문서 DB

장점:

- JSON-like document 구조 저장에 유리
- schema flexibility가 좋다

언제 쓰나:

- semi-structured app state
- API 응답 저장
- 유연한 metadata 저장

참고:

- [PostgreSQL JSON / JSONB](https://www.postgresql.org/docs/current/datatype-json.html)

## 15-3. 벡터 DB / vector search engine

장점:

- semantic similarity search
- dense retrieval
- 빠른 top-k

언제 쓰나:

- 문서 검색
- multimodal retrieval
- semantic recall

참고:

- [Qdrant docs](https://qdrant.tech/documentation/)
- [Milvus docs](https://milvus.io/docs)

## 15-4. 그래프 DB

장점:

- entity / relation / multi-hop
- schema-aware traversal
- explanation 가능한 연결 구조

언제 쓰나:

- ontology / knowledge graph
- relation-heavy retrieval
- Text2Cypher / graph reasoning

### 수업용 결론

> SQL / document / vector / graph는 경쟁 관계라기보다,  
> **무결성 / 문서 저장 / semantic retrieval / relation reasoning**을 각각 담당하는 레이어로 보면 좋다.

---

## 16. 현장 데이터 문제: 문서 포맷이 retrieval 품질을 결정한다

이번 주차에서 꼭 한 번 짚어줘야 할 현실 파트입니다.

실제 회사/기관 데이터는 깔끔한 plain text가 아닙니다.

- HWP
- 복잡한 표 기반 문서
- 스캔 PDF
- 표기 일관성이 없는 보고서
- 사람이 보기 좋게 만들어진 문서

즉, retrieval 문제는 단순히 embedding 문제가 아니라 **parse / structure / normalization** 문제이기도 합니다.

## 16-1. 왜 Markdown 얘기가 나오는가

AI-friendly format은 기계가 문장/문단 구조를 더 잘 읽을 수 있게 해줍니다.  
그래서 실제 정책/문서 작성 체계를 Markdown으로 옮기자는 얘기가 나옵니다.

공식 자료:

- [국가AI전략위, 문서 작성 체계 혁신으로 AI 활용 기반 구축](https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363)

### 이 파트에서 던질 수 있는 문장

> retrieval quality는 임베딩 모델만의 문제가 아니라,  
> **입력 데이터가 기계가 읽기 좋은 구조인가**의 문제이기도 하다.

---

## 17. 하이프를 어떻게 정리할 것인가

이번 주차에서 학생들에게 꼭 주고 싶은 태도는 이겁니다.

### 17-1. long context가 길어졌다고 RAG가 끝난 건 아니다

이건 이미 앞에서 본 것처럼 selection problem이 남아 있습니다.

### 17-2. memory/second brain/graph 하이프는 완전히 새로운 것이 아니다

개인 지식관리, 문서 연결, graph적 사고 자체는 예전부터 있었습니다.  
요즘의 차이는 **LLM이 이 구조를 query interface로 사용할 수 있게 되었고**, runtime / retriever / graph / memory layer와 결합되기 쉬워졌다는 점입니다.

### 17-3. 현업에서는 무엇이 진짜 중요한가

- retrieval quality
- parsing quality
- schema quality
- permission / approval
- latency
- evaluation
- update / freshness
- observability

즉, 실무에서 중요한 건 “하이프 단어”가 아니라 **파이프라인 전체 운영 품질**입니다.

---

## 18. 이번 주 수업에서 바로 써먹기 좋은 데모 목록

## 데모 1. Retrieval이 없을 때 vs 있을 때

같은 질문을 두 번 던집니다.

- without retrieval
- with retrieval

그리고 답변의 근거성과 specificity를 비교합니다.

## 데모 2. chunking이 잘못되면 어떻게 깨지는가

같은 문서를

- 너무 작게 자른 버전
- 너무 크게 자른 버전
- 적당한 overlap이 있는 버전

으로 나눠서 retrieval 결과를 비교합니다.

## 데모 3. top-k에 따라 답이 어떻게 달라지는가

- k=1
- k=3
- k=10

을 비교해서 recall/noise trade-off를 보여줍니다.

## 데모 4. long context 환상 깨기

- 문서 전체를 넣는 버전
- retrieve한 핵심 context만 넣는 버전

을 비교하고, [Lost in the Middle](https://arxiv.org/abs/2307.03172)을 같이 설명합니다.

## 데모 5. Text2Cypher

- schema 보여주기
- 자연어 질문 넣기
- 생성된 Cypher 보여주기
- DB 결과를 다시 자연어로 설명하게 하기

## 데모 6. memory on / off

- memory 없는 agent
- session memory 있는 agent
- long-term memory write policy가 있는 agent

세 가지를 비교합니다.

## 데모 7. memory write policy

예를 들어 아래 문장들을 각각 넣고 저장 여부를 토론하게 하면 좋습니다.

- “내 이름은 민수야” → 저장 가치 높음
- “오늘 점심은 우동 먹고 싶다” → 대체로 일회성
- “나는 늘 파이썬 예시를 선호한다” → 저장 가치 높음
- “우리 팀 발표는 다음 주 수요일 5시다” → session 또는 task memory 가치 높음
- “비밀번호는 1234야” → 저장하면 안 됨

---

## 19. 영상 자료

수업 전후에 보기 좋은 영상들입니다.

### GraphRAG / Graph DB / Text2Cypher

- [Microsoft GraphRAG Demo](https://www.youtube.com/watch?v=NV3vyWG2nxg)
- [Neo4j Text2Cypher / GraphRAG 실습 영상](https://www.youtube.com/watch?v=8uAVVJndHDw)
- [LlamaIndex Workshop: Building RAG with Knowledge Graphs](https://www.youtube.com/watch?v=hb8uT-VBEwQ)
- [Neo4j workshop: GraphRAG Python Package](https://neo4j.com/videos/road-to-nodes-mastering-retrieval-augmented-generation-with-the-graphrag-python-package/)

### ontology / knowledge graph 한국어 자료

- [기업이 꼭 알아야 할 '온톨로지'의 모든 것 - 김학래 교수](https://www.youtube.com/watch?v=W0MBC6in4Q4)

---

## 20. 이번 주 필수 읽기 / 선택 읽기

## 필수 읽기

1. [REALM](https://arxiv.org/abs/2002.08909)
2. [RAG (Lewis et al.)](https://arxiv.org/abs/2005.11401)
3. [Lost in the Middle](https://arxiv.org/abs/2307.03172)
4. [GraphRAG Overview](https://microsoft.github.io/graphrag/)
5. [GraphRAG Query Overview](https://microsoft.github.io/graphrag/query/overview/)
6. [LangGraph Memory Overview](https://docs.langchain.com/oss/python/langgraph/memory)

## 선택 읽기

7. [ReAct](https://arxiv.org/abs/2210.03629)
8. [Toolformer](https://arxiv.org/abs/2302.04761)
9. [Self-RAG](https://arxiv.org/abs/2310.11511)
10. [CRAG](https://arxiv.org/abs/2401.15884)
11. [Adaptive-RAG](https://arxiv.org/abs/2403.14403)
12. [GraphRAG paper](https://arxiv.org/abs/2404.16130)
13. [Anthropic Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
14. [MemGPT](https://arxiv.org/abs/2310.08560)
15. [Mem0 Memory Types](https://docs.mem0.ai/core-concepts/memory-types)
16. [Neo4j Text2Cypher Guide](https://neo4j.com/blog/genai/text2cypher-guide/)
17. [디지털 기록의 상호운용을 위한 지식그래프의 평가](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003019154)
18. [기관 정보의 의미적 연계를 위한 지식모델 설계와 지식그래프 구축](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003132524)

---

## 21. 스터디 질문 / 발표 질문

1. 왜 retrieval은 “모델 성능 보조”가 아니라 “context engineering 문제”인가?
2. REALM과 RAG가 말하는 parametric / non-parametric memory는 무엇인가?
3. Vanilla RAG가 실패하는 지점 5개만 꼽아보면 무엇인가?
4. long context가 길어져도 왜 RAG가 계속 필요한가?
5. Self-RAG / CRAG / Adaptive-RAG는 각각 Vanilla RAG의 어떤 약점을 겨냥하는가?
6. GraphRAG는 어떤 질문에서 유리한가?
7. graph DB는 vector DB를 대체하는가, 아니면 보완하는가?
8. 문서 세계에서 PK/FK 부재를 어떻게 보정할 수 있는가?
9. memory layer는 무엇을 저장해야 하고, 무엇은 저장하면 안 되는가?
10. hot path memory와 background memory는 어떤 trade-off를 가지는가?

---

## 22. 수업 후 과제 아이디어

### 과제 A. Vanilla RAG 손그림 그리기

아래를 직접 손으로 그려봅니다.

- indexing pipeline
- query-time pipeline
- prompt augmentation 위치
- failure point 3개 표시

### 과제 B. 같은 질문을 세 방식으로 답하게 만들기

같은 질문에 대해 아래 세 시스템을 비교합니다.

1. no retrieval
2. vanilla RAG
3. agentic RAG 또는 graph-aware retrieval

비교 항목:

- 정확성
- 구체성
- 근거성
- 비용/시간

### 과제 C. Memory write policy 설계

아래 규칙을 직접 정의해봅니다.

- 어떤 정보를 기억할 것인가
- 어떤 정보를 잊을 것인가
- 언제 write할 것인가
- 누가 write를 결정할 것인가
- 어느 저장소에 넣을 것인가

### 과제 D. ontology / entity resolution mini case

기관명 10개 정도를 가지고

- alias 통합
- canonical name 선정
- relation modeling
- graph schema 초안 작성

을 해봅니다.

---

## 23. 이번 주 핵심 문장만 다시 모아보기

1. **RAG는 외부 지식을 컨텍스트로 가져오는 장치다.**
2. **Memory는 과거 상호작용과 상태를 컨텍스트로 다시 넣는 장치다.**
3. **Vanilla RAG를 이해해야 advanced RAG의 문제의식이 보인다.**
4. **RAG는 토큰 제한 때문에만 필요한 게 아니라, relevant context를 고르는 문제라서 필요하다.**
5. **GraphRAG는 similarity search가 아니라 relation-aware retrieval까지 끌어들이는 방향이다.**
6. **Memory layer의 핵심은 저장소가 아니라 write/retrieve/reinject 정책이다.**
7. **실무에서 retrieval 품질은 모델만이 아니라 parse, format, schema, permission, eval이 같이 결정한다.**

---

## 24. 강의자 메모

이번 주를 잘 설명하려면 반드시 아래 순서를 유지하는 것이 좋습니다.

- “RAG가 뭔가요?”로 시작하지 말고, **왜 retrieval이 필요해졌는가**로 시작하기
- Vanilla RAG를 절대 빨리 넘기지 않기
- long context가 RAG를 대체하지 못하는 이유를 분명히 말하기
- GraphRAG는 “멋있어서”가 아니라 “질문 유형이 달라서” 필요하다고 설명하기
- memory는 chat history가 아니라 policy layer라고 설명하기
- 마지막엔 꼭 **현장 데이터 포맷 / 권한 / 평가 / 운영** 문제로 다시 내려오기

> 이번 주의 진짜 메시지는 기술 이름이 아니라,  
> **LLM에게 무엇을 언제 어떤 구조로 넣을 것인가** 입니다.
