# Ch4. Static RAG에서 Agentic RAG로

## 한 줄 핵심

최근 RAG의 변화는 더 큰 vector index 경쟁이 아니라, **retrieval을 고정 단계에서 agent의 행동으로 옮기는 변화**다.

## 0. 이 챕터를 왜 보는가

- Ch3에서 본 failure surface 때문에 static retrieve-first pipeline만으로는 부족한 경우가 드러난다.
- 이 챕터는 Self-RAG, CRAG, Adaptive-RAG를 하나의 흐름으로 묶어 “왜 agentic해졌는가”를 설명한다.

## 1. 핵심 메시지

- retrieval은 항상 한 번만 하면 되는 단계가 아니다.
- query rewrite, retrieval quality check, fallback, re-search는 모두 retrieval policy의 일부다.
- agentic RAG의 핵심은 멋있는 loop가 아니라, selection failure에 대한 보정 전략이다.

## 2. 먼저 잡고 들어갈 문제의식

Static RAG는 보통 아래 가정을 둔다.

1. 질문이 이미 적절하다.
2. 첫 retrieval에서 쓸 만한 후보가 잡힌다.
3. top-k 안의 결과를 잘 정렬하면 충분하다.
4. answer stage가 그 결과를 잘 활용한다.

하지만 실제 질문은 자주 애매하고, multi-hop이 섞여 있고, 첫 retrieval이 miss를 낸다. 그래서 retrieval을 고정된 한 단계가 아니라 “질문에 따라 조정 가능한 절차”로 보기 시작한다.

## 3. 핵심 source

### Source A. Self-RAG

- 링크: [arXiv 2310.11511](https://arxiv.org/abs/2310.11511)
- source type: paper
- Self-RAG는 retrieve, generate, critique를 self-reflection 구조로 묶는다.
- 여기서 중요한 포인트는 retrieval이 모델 바깥의 완전히 고정된 전처리가 아니라, 답변 과정 안에서 재검토 가능한 동작이 된다는 점이다.
- 읽을 때 붙잡을 문장:
  - “필요하면 찾아오고, 쓴 근거를 다시 비판하는 쪽으로 간다.”

### Source B. CRAG

- 링크: [arXiv 2401.15884](https://arxiv.org/abs/2401.15884)
- source type: paper
- CRAG는 retrieval 결과의 품질을 평가하는 모듈을 두고, 부실하면 correction이나 fallback을 시도한다.
- 핵심은 “retrieval result를 그냥 믿지 말자”는 매우 실무적인 감각이다.

### Source C. Adaptive-RAG

- 링크: [arXiv 2403.14403](https://arxiv.org/abs/2403.14403)
- source type: paper
- 모든 질문에 같은 retrieval budget과 같은 구조를 쓰지 말고, query complexity에 따라 retrieval mode를 바꾸려는 시도다.
- 이 논문은 retrieval policy selection을 직접 전면에 올린다는 점이 중요하다.

### Source D. Agentic RAG Survey

- 링크: [arXiv 2501.09136](https://arxiv.org/abs/2501.09136)
- source type: survey
- static pipeline을 넘어서 planning, tool use, reflection, multi-agent orchestration까지 묶어 taxonomy를 제시한다.
- 여기서 중요한 것은 taxonomy를 다 외우는 것이 아니라, “retrieve-first 고정관념이 깨졌다”는 메시지다.

## 4. 구조 설명

```mermaid
flowchart LR
    A["Static RAG"] --> B["Retrieve Once"]
    B --> C["Rerank"]
    C --> D["Answer"]
```

### Static RAG

위 baseline은 빠르고 단순하지만, 첫 retrieval 결과가 부실할 때 복구 여지가 작다.

```mermaid
flowchart TD
    Q["Query"] --> I["Interpret / Rewrite"]
    I --> R["Retrieve"]
    R --> E["Evaluate Evidence Quality"]
    E -->|Good| V["Verify / Critique"]
    E -->|Weak| S["Re-search / Switch Strategy"]
    S --> R
    V --> A["Answer"]
```

### Agentic RAG

핵심 차이는 단계 수가 늘어난 것이 아니라, retrieval이 query의 성격과 intermediate result에 따라 조정된다는 점이다.

### 대표 보정 패턴

- query rewrite
- retrieve again
- sparse/dense/hybrid 전환
- retrieval quality evaluator
- evidence verification
- ask-back or clarification

## 5. 한계와 반론

- loop가 늘어날수록 latency와 cost가 오른다.
- agentic orchestration이 복잡해질수록 디버깅이 어려워진다.
- 모든 질문에 loop가 필요한 것은 아니다. 쉬운 질의에는 static RAG가 더 낫다.

그래서 중요한 질문은 “agentic이 더 멋진가”가 아니라 “어느 실패를 보정하려는가”다.

## 6. 생각해볼 예시

- `질문 재작성 -> 검색 -> 평가 -> 재검색 -> 답변` 루프를 한 장 그림으로 직접 다시 그려 보면 agentic RAG의 차이가 빨리 보인다.
- 같은 질문에 대해 static RAG는 실패하지만 rewrite 후 회복하는 예시를 Lab 3와 연결해서 보면 좋다.
- “질문이 짧고 명확하면 static, 질문이 애매하거나 multi-hop이면 adaptive” 같은 정책 표를 스스로 만들어 보면 retrieval policy 감각이 생긴다.

## 7. 읽고 나서 스스로 설명해보기

- 최근 RAG의 핵심 변화는 retrieval을 pipeline의 한 줄에서 agent의 행동으로 옮긴 데 있다.
- Self-RAG, CRAG, Adaptive-RAG는 이름은 다르지만, retrieval failure를 그냥 통과시키지 않겠다는 공통 문제의식을 가진다.
- agentic RAG는 retrieval을 더 많이 하는 구조가 아니라, retrieval을 더 조건부로 수행하는 구조다.
- 질문에 따라 retrieval policy가 달라져야 한다는 감각이 중요하다.

## 8. 꼭 기억할 한 줄

> Agentic RAG의 핵심은 loop의 화려함이 아니라,  
> **retrieval을 고정 단계가 아니라 조정 가능한 행동으로 보는 것**이다.

## 9. 참고 링크

- Self-RAG: [https://arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511)
- CRAG: [https://arxiv.org/abs/2401.15884](https://arxiv.org/abs/2401.15884)
- Adaptive-RAG: [https://arxiv.org/abs/2403.14403](https://arxiv.org/abs/2403.14403)
- Agentic RAG Survey: [https://arxiv.org/abs/2501.09136](https://arxiv.org/abs/2501.09136)
