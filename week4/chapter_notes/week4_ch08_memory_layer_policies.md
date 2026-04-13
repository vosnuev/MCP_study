# Ch8. Memory Layer: 무엇을 언제 기억할 것인가

## 한 줄 핵심

Memory의 핵심은 저장소 이름이 아니라, **어떤 정보를 언제 memory로 승격하고 어떻게 다시 꺼내 쓸 것인가**의 write policy다.

## 0. 이 챕터를 왜 보는가

- Week 4의 메인은 RAG지만, memory를 같이 봐야 context engineering 축이 완성된다.
- memory를 “대화 로그 저장” 정도로 이해하면 실제 agent 시스템에서 바로 막힌다.
- Ch1의 external knowledge와 연결해서, memory를 “과거 상호작용을 대상으로 한 retrieval layer”로 이해하는 것이 중요하다.

## 1. 핵심 메시지

- short-term memory와 long-term memory는 같은 저장소의 크기 차이가 아니라 역할 차이다.
- semantic, episodic, procedural memory는 저장해야 할 정보 종류가 다르다.
- memory의 핵심은 무조건 저장하는 것이 아니라, 어떤 사실을 승격할지 정하는 정책이다.

## 2. 먼저 잡고 들어갈 문제의식

실제 agent를 만들다 보면 곧바로 이런 문제가 생긴다.

- 모든 대화 로그를 그대로 넣으면 너무 길다.
- 중요한 사실과 잡담을 구분해야 한다.
- 사용자 선호, 미해결 작업, 계정 상태, 프로젝트 맥락은 다음 대화에서 계속 필요할 수 있다.
- 하지만 모든 이벤트를 long-term memory로 올리면 노이즈가 폭발한다.

즉 memory는 “저장할까 말까”의 정책 문제이자, retrieval 문제다.

## 3. 핵심 source

### Source A. OpenAI Agents SDK Sessions

- 링크: [https://openai.github.io/openai-agents-python/sessions/](https://openai.github.io/openai-agents-python/sessions/)
- source type: official docs
- session history를 built-in conversation memory layer로 제공한다.
- 이 문서는 short-term conversational memory의 실용적 baseline을 보여준다.

### Source B. LangGraph Memory / Add-memory docs

- 링크: [Memory](https://docs.langchain.com/oss/python/langgraph/memory), [Add Memory](https://docs.langchain.com/oss/python/langgraph/add-memory)
- source type: official docs
- short-term state와 long-term persistence를 구분해서 설명한다.
- thread state와 namespace-scoped memory 구분이 핵심이다.

### Source C. MemGPT

- 링크: [arXiv 2310.08560](https://arxiv.org/abs/2310.08560)
- source type: paper
- context window를 operating system의 memory hierarchy처럼 보자는 framing이 핵심이다.
- short context, external storage, paging 같은 감각을 memory 설계와 연결한다.

### Source D. Mem0

- 링크: [arXiv 2504.19413](https://arxiv.org/abs/2504.19413)
- source type: paper
- production memory 관점에서 salient information extraction, consolidation, retrieval, graph-based memory 같은 방향을 제시한다.
- “다 저장”이 아니라 “중요한 것을 추려 장기 기억화한다”는 실무 감각을 잘 보여준다.

## 4. 구조 설명

```mermaid
flowchart TD
    A["Interaction Log"] --> B["Salient Fact Extraction"]
    B --> C["Short-term State"]
    B --> D["Long-term Memory Store"]
    C --> E["Immediate Reinjection"]
    D --> F["Selective Retrieval"]
    F --> G["Future Turn Context"]
```

### short-term memory

- 현재 대화 thread 안에서 유지되는 맥락
- 최근 발화, 현재 작업 상태, 임시 변수

### long-term memory

- 다음 세션까지 살아남아야 하는 정보
- 사용자 선호, 장기 프로젝트 맥락, 반복되는 업무 패턴

### 기억의 종류

- semantic memory: 사용자/도메인에 대한 사실
- episodic memory: 특정 사건이나 상호작용 기록
- procedural memory: 자주 쓰는 방법, workflow, 습관

### write policy 예시

```mermaid
flowchart LR
    A["New Event"] --> B{"Should We Persist?"}
    B -->|No| C["Keep in Session Only"]
    B -->|Yes, explicit preference| D["Immediate Write"]
    B -->|Maybe, long dialogue pattern| E["Background Consolidation"]
    D --> F["Long-term Memory"]
    E --> F
    F --> G["Selective Reinjection"]
```

- 바로 저장: 명시적 선호, 계정 정보, 장기 프로젝트
- background 요약 후 저장: 긴 대화에서 추출된 안정적 사실
- 저장하지 않음: 잡담, 일회성 감탄, 불확실한 추정

## 5. 한계와 반론

- memory를 많이 저장할수록 personalization이 좋아진다는 보장은 없다.
- 잘못 추출한 memory는 오랫동안 agent를 오염시킨다.
- privacy, deletion, expiry, user control이 모두 필요하다.

그래서 memory 시스템은 retrieval 품질뿐 아니라 write quality와 governance까지 함께 봐야 한다.

## 6. 생각해볼 예시

- `no memory / full history / selective memory` 세 모드를 Lab 3와 연결해서 비교해 보면 memory policy 차이가 분명해진다.
- hot path immediate write와 background consolidation을 두 갈래 그림으로 다시 그려 보면 write policy의 차이가 바로 보인다.
- `user preference`, `unresolved task`, `project context`를 memory object 예시로 놓고 보면 어떤 정보가 장기 기억으로 승격될지 감이 잡힌다.

## 7. 읽고 나서 스스로 설명해보기

- memory는 대화 로그 저장소가 아니라, 어떤 사실을 장기 상태로 승격할지 정하는 정책이다.
- RAG가 외부 문서를 대상으로 한 retrieval이라면, memory는 과거 상호작용을 대상으로 한 retrieval이라고 볼 수 있다.
- 중요한 건 저장 공간이 아니라 write policy와 reinjection policy다.
- 모든 대화를 넣는 것과 필요한 사실만 다시 넣는 것은 완전히 다른 시스템이다.

## 8. 꼭 기억할 한 줄

> Memory의 핵심은 저장이 아니라,  
> **무엇을 기억으로 승격하고 어떻게 다시 주입할 것인가**다.

## 9. 참고 링크

- OpenAI Agents SDK Sessions: [https://openai.github.io/openai-agents-python/sessions/](https://openai.github.io/openai-agents-python/sessions/)
- LangGraph Memory: [https://docs.langchain.com/oss/python/langgraph/memory](https://docs.langchain.com/oss/python/langgraph/memory)
- LangGraph Add Memory: [https://docs.langchain.com/oss/python/langgraph/add-memory](https://docs.langchain.com/oss/python/langgraph/add-memory)
- MemGPT: [https://arxiv.org/abs/2310.08560](https://arxiv.org/abs/2310.08560)
- Mem0: [https://arxiv.org/abs/2504.19413](https://arxiv.org/abs/2504.19413)
