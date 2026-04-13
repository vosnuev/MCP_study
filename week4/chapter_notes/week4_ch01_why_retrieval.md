# Ch1. 왜 Retrieval이 필요해졌는가

## 한 줄 핵심

Retrieval은 LLM이 약해서 붙인 보조 기능이 아니라, **지식을 모델 파라미터 밖으로 분리해 더 최신이고 더 통제 가능하게 다루려는 설계 전환**에서 나왔다.

## 0. 이 챕터를 왜 보는가

- RAG를 제대로 이해하려면 먼저 “왜 처음부터 retrieval을 붙이려 했는가”를 알아야 한다.
- 이 챕터는 Week 4 전체의 출발점이다.
- Ch2의 Vanilla RAG baseline과 Ch8의 memory layer까지 모두 이 문제의식에서 이어진다.

## 1. 핵심 메시지

- 초기 LLM은 강력했지만, 최신성, 사실성, 내부 지식 접근성에서 구조적 한계를 드러냈다.
- retrieval은 재학습 비용을 줄이고 지식 사용을 더 modular하게 만들려는 방향이었다.
- RAG의 핵심은 “모델이 다 기억한다”가 아니라 “모델은 읽고 답하고, 지식은 밖에서 가져온다”이다.

## 2. 먼저 잡고 들어갈 문제의식

GPT 계열 모델이 대중에게 강한 인상을 준 이유는 언어 능력 자체가 상당히 자연스러웠기 때문이다. 하지만 서비스나 업무 환경으로 들어오면 바로 다른 질문이 생긴다.

- 오늘 바뀐 정보는 어떻게 반영할 것인가?
- 회사 내부 문서는 어떻게 쓸 것인가?
- 모델이 근거 없이 말할 때 무엇으로 통제할 것인가?
- 새로운 사실을 반영하려고 매번 재학습할 것인가?

이 문제를 그대로 두면 모델은 “말은 잘하지만, 아는 내용의 출처와 최신성을 제어하기 어려운 시스템”으로 남는다. Retrieval은 바로 이 지점에서 등장한다.

## 3. 핵심 source

### Source A. REALM: Retrieval-Augmented Language Model Pre-Training

- 링크: [arXiv 2002.08909](https://arxiv.org/abs/2002.08909)
- source type: paper
- 이 논문은 지식을 모델 파라미터에만 넣는 대신, 외부 문서를 retrieve해서 사용하는 방향을 pre-training 단계까지 끌고 간다.
- 핵심 framing은 “knowledge access를 더 modular하고 interpretable하게 만들자”에 가깝다.
- 읽을 때 붙잡을 문장:
  - “모델 안에 다 넣는 대신, 필요한 문서를 찾아 읽게 하자.”
  - “retrieval은 나중에 붙은 UX 기능이 아니라, 지식 접근 방식을 바꾸는 연구 흐름이었다.”

### Source B. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- 링크: [arXiv 2005.11401](https://arxiv.org/abs/2005.11401)
- source type: paper
- 이 논문은 `parametric memory`와 `non-parametric memory`라는 framing을 널리 퍼뜨렸다.
- 모델 가중치 안의 지식만으로는 부족하고, 외부 코퍼스를 같이 쓰는 구조가 필요하다는 점을 보다 명확한 baseline으로 제시한다.
- 읽을 때 붙잡을 문장:
  - “RAG는 모델의 기억과 외부 저장소를 같이 쓰는 구조다.”
  - “생성 모델과 검색기를 분리하되, 답변 시점에 다시 합친다.”

### Source C. GPT-3: Language Models are Few-Shot Learners

- 링크: [arXiv 2005.14165](https://arxiv.org/abs/2005.14165)
- source type: paper
- GPT-3는 모델 규모만으로도 놀라운 few-shot behavior가 나온다는 점을 보여줬지만, 최신 정보 grounding이나 내부 문서 access 자체를 해결하지는 못했다.
- 이 source는 retrieval의 직접 제안서라기보다, “큰 모델만으로는 무엇이 안 풀리는가”를 보여주는 배경 자료로 유용하다.

## 4. 구조 설명

retrieval 이전의 기본 가정은 이렇다.

1. 학습 시점에 모델이 충분한 지식을 흡수한다.
2. 추론 시점에는 그 지식을 파라미터에서 꺼내 쓴다.

retrieval은 이 가정을 바꾼다.

1. 모델은 질문을 이해하고 읽고 답하는 역할을 맡는다.
2. 지식은 외부 문서 저장소에 둔다.
3. 질문 시점에 필요한 후보를 가져온다.
4. 그 결과를 context로 재주입한다.

이 설계의 의미는 단순하다.  
지식의 update와 모델의 update를 약하게 분리한다는 점이다.

## 5. 한계와 반론

- retrieval이 붙었다고 hallucination이 사라지는 것은 아니다.
- 외부 문서를 붙이면 근거는 늘어나지만, retrieval miss가 나면 오히려 잘못된 문서에 grounded될 수 있다.
- 실제로는 문서 품질, chunking, index, rerank, prompt placement까지 모두 같이 설계해야 한다.

즉 retrieval은 만능 해법이 아니라, “지식 문제를 더 잘 통제할 수 있게 만드는 구조적 타협안”이다.

## 6. 생각해볼 예시

- “모델이 모든 걸 기억해야 하는 세계”와 “모델은 읽고 답하고 지식은 밖에 있는 세계”를 대비해 보면 retrieval의 필요성이 더 잘 보인다.
- `최신 뉴스`, `내부 위키`, `정확한 근거 요구`라는 세 상황을 떠올려 보면 retrieval이 왜 자연스러운 해결책인지 더 분명해진다.
- “왜 재학습 대신 retrieval이었을까?”라는 질문을 스스로 던져 보면 Ch2로 자연스럽게 이어진다.

## 7. 읽고 나서 스스로 설명해보기

- 초기 LLM의 문제는 말을 못하는 것이 아니라, 필요한 사실을 추론 시점에 통제해서 가져오지 못한다는 점이다.
- retrieval은 모델 성능을 덧칠하는 기술이 아니라, 지식 접근 경로를 바꾸는 설계다.
- REALM은 modular knowledge access의 감각을 주고, RAG는 그 구조를 더 널리 쓰이는 baseline으로 만든다.
- 이 시점부터 지식은 모델 내부 기억만이 아니라, 외부 저장소와 retrieval 절차를 포함한 시스템 문제가 된다.

## 8. 꼭 기억할 한 줄

> Retrieval의 출발점은 성능 트릭이 아니라,  
> **지식을 모델 바깥에서 더 최신이고 더 통제 가능하게 다루려는 발상**이다.

## 9. 참고 링크

- REALM: [https://arxiv.org/abs/2002.08909](https://arxiv.org/abs/2002.08909)
- RAG: [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
- GPT-3: [https://arxiv.org/abs/2005.14165](https://arxiv.org/abs/2005.14165)
