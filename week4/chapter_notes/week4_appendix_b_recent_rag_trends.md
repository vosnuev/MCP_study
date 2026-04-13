# Appendix B. 최근 동향 / 평가 / 논문 스냅샷

## 한 줄 핵심

최근 RAG의 키워드는 더 큰 index가 아니라, **더 선택적이고 더 계층적이며 더 평가 가능한 retrieval**이다.

## 0. 왜 appendix로 두는가

- 최신 흐름은 빠르게 바뀌고, 이 자료의 core narrative를 흐릴 수 있다.
- 그래서 본문보다는 “지금 연구가 어디로 가는가”를 잡는 보조 자료로 두는 편이 좋다.

## 1. 핵심 메시지

- static dense retrieval 경쟁에서 agentic orchestration, hierarchical retrieval, multimodal grounding, evaluation으로 중심축이 이동하고 있다.
- benchmark 숫자보다 evidence quality, traceability, evaluation protocol이 더 중요해지고 있다.

## 2. 핵심 source

### Source A. Agentic RAG Survey

- 링크: [arXiv 2501.09136](https://arxiv.org/abs/2501.09136)
- source type: survey
- planning, tool use, reflection, multi-agent 구조까지 agentic RAG를 폭넓게 묶는다.

### Source B. RAG Evaluation Survey

- 링크: [arXiv 2504.14891](https://arxiv.org/abs/2504.14891)
- source type: survey
- retrieval quality와 answer quality를 어떻게 나눠 평가할지, evaluation 설계가 왜 중요한지를 정리한다.

### Source C. Multimodal RAG Survey

- 링크: [arXiv 2504.08748](https://arxiv.org/abs/2504.08748)
- source type: survey
- 문서가 텍스트만이 아니라 이미지, 표, 차트, 레이아웃까지 포함하는 현실을 보여준다.

### Source D. TREC RAG Track Overview

- 링크: [arXiv 2603.09891](https://arxiv.org/abs/2603.09891)
- source type: overview
- RAG가 단순 데모를 넘어 평가 가능한 태스크와 shared benchmark로 이동하고 있다는 점을 보여준다.

## 3. 읽고 나서 정리할 문장

- 최근 흐름은 더 큰 vector DB 경쟁이 아니라, retrieval policy와 evaluation 체계를 정교하게 만드는 쪽이다.
- RAG는 답변만 평가하면 안 되고, retrieval trace와 evidence quality를 함께 봐야 한다.
- 멀티모달과 hierarchy는 현실 데이터가 텍스트 한 줄짜리가 아니기 때문에 자연스럽게 등장한 방향이다.

## 4. 더 생각해볼 포인트

- recent trends를 볼 때는 `agentic`, `hierarchical`, `multimodal`, `evaluation` 네 축으로 먼저 정리해 보면 좋다.
- 이 자료에서는 깊게 다루기보다, Ch4, Ch5, Appendix A와 어떻게 연결되는지 보는 편이 더 중요하다.

## 5. 꼭 기억할 한 줄

> 최근 RAG의 경쟁력은 retrieval을 더 많이 하는 것이 아니라,  
> **더 잘 고르고 더 잘 평가하는 것**에 있다.

## 6. 참고 링크

- Agentic RAG Survey: [https://arxiv.org/abs/2501.09136](https://arxiv.org/abs/2501.09136)
- RAG Evaluation Survey: [https://arxiv.org/abs/2504.14891](https://arxiv.org/abs/2504.14891)
- Multimodal RAG Survey: [https://arxiv.org/abs/2504.08748](https://arxiv.org/abs/2504.08748)
- TREC RAG Track Overview: [https://arxiv.org/abs/2603.09891](https://arxiv.org/abs/2603.09891)
