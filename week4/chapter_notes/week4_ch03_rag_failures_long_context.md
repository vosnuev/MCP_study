# Ch3. Vanilla RAG Failure Surface와 Long Context 신화

## 한 줄 핵심

문제는 context를 많이 넣을 수 있느냐가 아니라, **지금 필요한 context를 얼마나 잘 고를 수 있느냐**다.

## 0. 이 챕터를 왜 보는가

- Ch2에서 baseline을 배웠다면, 이제 그 baseline이 실제로 어디서 깨지는지 봐야 한다.
- 이 챕터는 long context가 커졌으니 RAG가 필요 없다는 오해를 반박하는 역할도 한다.
- Ch4의 agentic RAG는 대부분 여기서 드러난 failure를 줄이려는 시도로 볼 수 있다.

## 1. 핵심 메시지

- retrieval failure는 단순히 “모델이 멍청하다”로 설명되지 않는다.
- chunking, query formulation, top-k, rerank, evidence placement가 모두 failure surface다.
- long context window가 커져도 relevance selection 문제는 사라지지 않는다.

## 2. 먼저 잡고 들어갈 문제의식

현장에서 자주 나오는 착각은 이렇다.

- context window가 커졌으니 그냥 문서를 많이 넣으면 된다.
- retrieval이 귀찮다면 full document를 넣으면 된다.
- top-k를 크게 늘리면 정답이 더 잘 나온다.

하지만 실제로는 반대 질문이 더 중요하다.

- 너무 많은 문서를 넣으면 오히려 relevant evidence가 묻히지 않는가?
- 정답이 중간에 있을 때 모델은 그걸 안정적으로 집어낼 수 있는가?
- retrieval 품질이 낮을 때 answer stage가 그 문제를 복구할 수 있는가?

## 3. 핵심 source

### Source A. Lost in the Middle: How Language Models Use Long Contexts

- 링크: [arXiv 2307.03172](https://arxiv.org/abs/2307.03172)
- source type: paper
- 이 논문은 긴 context를 처리할 수 있다는 것과, 그 안에서 relevant information을 잘 사용하는 것은 다른 문제라는 점을 보여준다.
- 특히 중요한 정보가 context 중간에 있을 때 성능이 떨어지는 패턴이 핵심이다.
- 읽을 때 붙잡을 문장:
  - “긴 context는 용량 문제를 완화할 뿐, selection 문제를 해결하지 않는다.”
  - “필요한 evidence를 잘 배치하는 것 자체가 별도 설계 문제다.”

### Source B. Contextual Retrieval

- 링크: [Anthropic Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- source type: vendor blog
- retrieval 품질을 높이기 위해 chunk 자체를 더 문맥적으로 표현하고, sparse와 dense를 함께 쓰는 전략을 제안한다.
- implicit message는 간단하다. baseline retrieval이 생각보다 자주 틀리며, 이 문제를 downstream generation이 자동으로 해결해 주지 않는다는 것이다.

### Source C. Effective context engineering for AI agents

- 링크: [Anthropic Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- source type: engineering article
- context를 static prompt로 보지 말고, just-in-time selection 문제로 보자는 framing이 중요하다.
- 이 관점은 이후의 agentic retrieval, memory reinjection, tool result selection으로 자연스럽게 연결된다.

## 4. 구조 설명

```mermaid
flowchart TD
    A["Question"] --> B["Query Formulation"]
    B --> C["Candidate Retrieval"]
    C --> D["Rerank"]
    D --> E["Context Placement"]
    E --> F["Model Use of Evidence"]

    B --> B1["Ambiguous Query"]
    C --> C1["Recall Miss / Noise"]
    D --> D1["Ordering Gain Only"]
    E --> E1["Middle Gets Buried"]
    F --> F1["Grounded or Misled Answer"]
```

### RAG가 깨지는 대표 지점

1. 문서를 잘못 자른다.
2. query가 애매해서 잘못된 후보를 가져온다.
3. top-k가 너무 작아 정답 후보를 놓친다.
4. top-k가 너무 커 irrelevant evidence가 늘어난다.
5. rerank가 ordering은 고쳐도 recall failure는 복구하지 못한다.
6. prompt 안에서 evidence가 묻혀 model이 제대로 읽지 못한다.

### Long context가 해결하는 것과 해결하지 못하는 것

```mermaid
flowchart LR
    A["Long Context"] --> B["Can Fit More Tokens"]
    A --> C["Does Not Solve Selection"]
    C --> D["What Is Relevant?"]
    C --> E["Where Is Evidence Placed?"]
    C --> F["How Much Noise Is Added?"]
```

해결하는 것:

- 더 많은 토큰을 한 번에 넣을 수 있다.
- 전체 문서를 쪼개지 않고 볼 수 있는 경우가 늘어난다.

해결하지 못하는 것:

- 지금 relevant한 evidence가 무엇인지 고르는 문제
- 여러 후보 중 noise를 제거하는 문제
- 중간 위치에 있는 근거를 안정적으로 사용하는 문제
- 질문에 맞게 evidence를 재조합하는 문제

즉 long context는 retrieval의 대체제가 아니라, retrieval과 context design을 다시 설계하게 만드는 조건 변화에 가깝다.

## 5. 한계와 반론

- long context가 실제로 유용한 사례는 분명 있다. 특히 구조화된 긴 문서를 한 번에 검토해야 하는 업무에서는 매우 강하다.
- 하지만 이것이 “RAG 불필요”를 의미하지는 않는다.
- 오히려 문서 수가 많아질수록, 권한과 비용 제약이 있을수록, 그리고 relevance selection이 중요할수록 retrieval은 계속 필요하다.

## 6. 생각해볼 예시

- `top-k`를 늘릴수록 recall은 오르지만 noise도 오른다는 표를 직접 비교해 보면 좋다.
- `lost in the middle`의 U-shape intuition을 단순한 그림으로 다시 그려 보면 왜 middle placement가 문제인지 잘 보인다.
- “책 전체를 던져주는 것”과 “정답이 있는 몇 페이지를 골라주는 것”을 비교해 보면 long context와 selective context의 차이가 직관적으로 잡힌다.

## 7. 읽고 나서 스스로 설명해보기

- 많이 넣는 것과 잘 고르는 것은 전혀 다른 문제다.
- long context는 RAG를 없애는 기술이 아니라, context selection을 더 중요하게 만드는 조건이다.
- retrieval이 틀리면 generation이 똑똑하더라도 그 위에서 할 수 있는 복구에는 한계가 있다.
- 이 failure surface를 줄이려는 시도가 rerank, contextual retrieval, 그리고 agentic RAG다.

## 8. 꼭 기억할 한 줄

> 긴 context가 있다고 relevance selection 문제가 사라지지는 않는다.  
> **좋은 context는 긴 context와 다르다.**

## 9. 참고 링크

- Lost in the Middle: [https://arxiv.org/abs/2307.03172](https://arxiv.org/abs/2307.03172)
- Contextual Retrieval: [https://www.anthropic.com/news/contextual-retrieval](https://www.anthropic.com/news/contextual-retrieval)
- Effective context engineering: [https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
