# Ch2. Vanilla RAG Baseline: 구조와 시퀀스

## 한 줄 핵심

Vanilla RAG는 “문서를 붙인다”가 아니라, **search engine + context builder + generator를 연결한 파이프라인**이다.

## 0. 이 챕터를 왜 보는가

- Ch1이 retrieval의 동기를 설명했다면, 이 챕터는 그 아이디어가 실제 시스템에서 어떤 시퀀스로 구현되는지 보여준다.
- 이후의 rerank, long context, agentic RAG, GraphRAG는 모두 이 baseline을 기준으로 어디를 바꾸는지 설명된다.

## 1. 핵심 메시지

- RAG는 offline indexing 단계와 online query 단계로 나뉜다.
- retrieval 품질은 generation 품질의 상한선을 만든다.
- top-k, chunking, rerank는 세부 옵션이 아니라 baseline을 구성하는 핵심 의사결정이다.

## 2. 먼저 잡고 들어갈 문제의식

RAG를 오해하는 가장 흔한 방식은 이렇다.

- “문서 몇 개 찾아서 prompt에 붙이는 것”
- “벡터 DB 붙이는 것”
- “검색을 LLM에 연결한 것”

이 설명들은 틀린 말은 아니지만 너무 납작하다. 실제로는 다음 질문들이 숨어 있다.

- 문서를 어떤 단위로 자를 것인가?
- sparse와 dense 중 어떤 retriever를 쓸 것인가?
- 몇 개를 먼저 가져오고, 몇 개를 다시 정렬할 것인가?
- 문서와 query를 어떤 표현 공간에서 비교할 것인가?
- 가져온 evidence를 어떤 형식으로 LLM에게 보여줄 것인가?

## 3. 핵심 source

### Source A. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- 링크: [arXiv 2005.11401](https://arxiv.org/abs/2005.11401)
- source type: paper
- RAG paper는 retrieval + generation 결합 구조를 canonical baseline으로 제시한다.
- 여기서 중요한 것은 논문이 모든 production 세부 구현을 다 말한다는 점이 아니라, “external corpus retrieval을 generation에 붙이는 기본 틀”을 만든다는 점이다.
- 읽을 때 붙잡을 문장:
  - “RAG는 retrieval 결과를 참고한 generation의 baseline이다.”
  - “먼저 찾고, 그 결과를 context로 붙이고, 그다음 답한다.”

### Source B. Contextual Retrieval

- 링크: [Anthropic Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- source type: vendor blog / practical framing
- 이 글은 retrieval step 그 자체가 얼마나 자주 실패하는지, 그리고 chunk와 query를 더 문맥적으로 표현하는 것이 왜 중요한지를 강조한다.
- vanilla pipeline이 충분히 단순하지 않다는 점, 즉 retrieval quality가 downstream answer quality를 직접 제한한다는 점을 실무 관점에서 잘 보여준다.

### Source C. OpenAI Function Calling / Tools Guide

- 링크: [Function Calling](https://developers.openai.com/api/docs/guides/function-calling), [Tools](https://developers.openai.com/api/docs/guides/tools)
- source type: official docs
- 이 문서들은 retrieval을 포함한 외부 시스템 호출이 결국 model input으로 다시 돌아온다는 실무 관점을 준다.
- 읽을 때 붙잡을 문장:
  - “retrieval도 넓게 보면 tool result injection이다.”
  - “RAG는 search-only 기술이 아니라 context assembly 기술이다.”

## 4. 구조 설명

```mermaid
flowchart LR
    A["Documents"] --> B["Chunking"]
    B --> C["Embedding / Keyword Features"]
    C --> D["Indexes<br/>Vector / Keyword / Metadata"]
    E["User Query"] --> F["Query Representation"]
    F --> G["Top-k Retrieval"]
    G --> H["Rerank (Optional)"]
    H --> I["Context Assembly"]
    D --> G
    I --> J["LLM Answer"]
```

### Offline indexing

1. 문서를 수집한다.
2. chunk로 나눈다.
3. 각 chunk에 embedding을 만든다.
4. vector index, keyword index, metadata index를 준비한다.

### Online query

1. 사용자 질문을 받는다.
2. query를 embedding하거나 keyword query로 바꾼다.
3. top-k 후보를 찾는다.
4. 필요하면 rerank한다.
5. 선별된 evidence를 prompt에 넣는다.
6. model이 답변을 생성한다.

이 흐름을 볼 때 중요한 건 indexing과 query-time이 분리된다는 점이다.  
offline에서 corpus를 준비하고, online에서 query를 그 준비된 index 위에 투사한다.

### 중요한 의사결정

- chunk size가 너무 작으면 의미 단위가 깨지고, 너무 크면 noise가 많아진다.
- top-k가 너무 작으면 recall이 떨어지고, 너무 크면 irrelevant context가 늘어난다.
- rerank는 candidate ordering을 개선하지만 candidate generation을 대체하지 못한다.

```mermaid
flowchart TD
    A["Chunk Size"] --> B["Recall / Precision Trade-off"]
    C["Retriever Type"] --> B
    D["Top-k"] --> B
    E["Rerank"] --> F["Ordering Quality"]
    G["Prompt Placement"] --> H["Answer Usability"]
    B --> H
    F --> H
```

## 5. 한계와 반론

- vanilla RAG는 baseline이지만, single-shot retrieve-first 구조라는 한계를 가진다.
- 질문이 애매하거나 multi-hop이면 첫 retrieval에서 충분한 evidence를 못 가져올 수 있다.
- retrieval 결과가 길수록 answer가 좋아진다고 가정하면 long-context failure를 놓치게 된다.

그래서 이 챕터는 “이 구조가 정답이다”가 아니라 “이 구조를 정확히 알아야 이후의 개선안을 이해할 수 있다”는 역할을 맡는다.

## 6. 생각해볼 예시

- indexing 단계와 query 단계를 swimlane처럼 나눠 보면 구조를 훨씬 빨리 잡을 수 있다.
- `top-k=3`과 `top-k=20`을 비교해 보면 recall과 noise가 함께 움직인다는 감각이 바로 잡힌다.
- `retrieve -> rerank -> answer` 순서를 Lab 1 하단 rerank extension과 연결해 보면 baseline이 더 선명해진다.

## 7. 읽고 나서 스스로 설명해보기

- Vanilla RAG는 검색된 문서를 붙이는 것이 아니라, 문서를 준비하는 offline 단계와 질문 시점의 online 단계를 분리한 구조다.
- 답변 품질은 결국 retrieval stage가 가져온 후보의 질에 상한이 생긴다.
- rerank가 강력한 이유는 ordering을 잘하기 때문이지, 없는 정답을 만들어내기 때문이 아니다.
- RAG를 이해한다는 것은 모델보다도 pipeline의 각 지점을 이해한다는 뜻이다.

## 8. 꼭 기억할 한 줄

> Vanilla RAG는 단순한 검색 부가기능이 아니라,  
> **후보 생성과 context 조립을 포함한 baseline 파이프라인**이다.

## 9. 참고 링크

- RAG paper: [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
- Contextual Retrieval: [https://www.anthropic.com/news/contextual-retrieval](https://www.anthropic.com/news/contextual-retrieval)
- OpenAI Function Calling: [https://developers.openai.com/api/docs/guides/function-calling](https://developers.openai.com/api/docs/guides/function-calling)
- OpenAI Tools: [https://developers.openai.com/api/docs/guides/tools](https://developers.openai.com/api/docs/guides/tools)
