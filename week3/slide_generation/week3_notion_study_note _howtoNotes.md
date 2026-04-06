# [AI Agent Study] Week 3 학습 자료
## 주제: Prompting, Context Engineering, Prompt Harness, 그리고 Prompting의 한계 이후

> 이번 주 핵심 메시지  
> **프롬프트는 “말을 잘 거는 기술”이 아니라, 모델에게 일을 시키기 위한 인터페이스를 설계하고 검증하는 작업이다.**

---

# 0. 왜 이번 주에 Prompting을 다루는가

지난주에는 아래를 중심으로 봤습니다.

- LLM은 결국 **입력 context를 보고 다음 출력을 계산하는 모델**
- runtime / host app이 **실행, 상태 관리, tool integration**을 담당
- 따라서 **무엇을 context로 넣느냐**가 agent 품질을 좌우함

이번 주에는 그 연장선에서,  
**context를 가장 직접적으로 설계하는 앞단 인터페이스인 prompting**을 다룹니다.

즉 이번 주는 “프롬프트 잘 쓰는 꿀팁”보다 아래 질문에 답하는 시간이 됩니다.

- 좋은 prompt는 구조적으로 어떻게 생겼는가?
- 어떤 prompt가 왜 더 잘 작동하는가?
- prompting 연구는 어떤 문제를 해결하려고 발전했는가?
- “좋아 보이는 prompt”를 넘어서, 더 나은 prompt인지 어떻게 검증할 수 있는가?
- 왜 결국 prompting만으로는 부족해서 SFT / RLHF / DPO 같은 학습 레이어가 등장했는가? (프롬프팅 이후의  단계  )

---

# 1. 이번 주 학습 목표

## 반드시 가져가야 하는 것
1. **좋은 prompt와 나쁜 prompt의 차이**를 실제 예시로 설명할 수 있다.
2. **System / Developer / User / Context / Example / Output Contract** 같은 프롬프트 레이어를 구분할 수 있다.
3. 모델이 prompt를 실제로는 **최종 token sequence**로 본다는 감각을 가진다.
4. **Jinja2 같은 템플릿 엔진**을 왜 쓰는지 설명할 수 있다.
5. **CoT / ReAct / Self-Consistency / Least-to-Most** 같은 연구 흐름이 왜 나왔는지 안다.
6. 논문에서 prompting을 어떻게 **benchmark / eval** 했는지 읽을 수 있다.
7. 작은 **prompt harness**를 만들어 Prompt A/B를 비교할 수 있다.
8. prompting의 한계를 이해하고, 왜 **SFT / RLHF / DPO / Constitutional AI**로 이어지는지 설명할 수 있다.

---

# 2. 이번 주 강의 흐름

## Chapter 0. 지난주 recap: “모든 건 context”
- LLM은 결국 context를 보고 다음 출력을 계산한다.
- prompting은 그 context를 가장 직접적으로 설계하는 레이어다.
- 좋은 prompting = 좋은 context engineering의 시작점

## Chapter 1. 좋은 prompt / 나쁜 prompt 비교
- 같은 task를 가지고 prompt만 바꿨을 때 결과가 어떻게 달라지는지 확인
- 애매한 지시 / 형식 없음 / 제약 없음 / 예시 없음 → 실패 사례 보기
- 명확한 instruction / context / format / done criteria → 개선 사례 보기

---

### Chapter 1 추가. 왜 이 장을 먼저 다루는가

#### 이 장에서 밀어야 할 핵심 메시지
- 모두가 "프롬프트가 중요하다"는 말은 안다. 하지만 **agent를 만드는 개발자 입장**에서는 그 말이 너무 추상적이다.
- 이번 장에서는 prompt를 "말을 잘 거는 문장력"이 아니라, **작은 모델에서도 원하는 동작을 최대한 안정적으로 끌어내는 제어 인터페이스**로 설명하는 것이 좋다.
- 즉 질문은 "프롬프트를 길게 쓰면 좋은가?"가 아니라, **어떤 정보를 어떤 구조로 넣어야 모델이 덜 헷갈리고, 덜 거짓말하고, 덜 돈을 쓰는가**가 된다.

#### 왜 production / agent setting에서 더 중요해지는가
- frontier model을 항상 켜 두면 품질은 편해지지만, 서비스에서는 **비용과 latency 때문에 항상 가능한 선택이 아니다.**
- Artificial Analysis의 **2025 Year-End Edition**은 reasoning model이 workload를 키우는 대표 요인으로 **~10x tokens/query**, agent workload를 키우는 요인으로 **~20x requests/use**를 제시한다. 이 내용은 본문 **p.12**이며 PDF 뷰어 기준으로는 **10쪽**이다.  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- exact한 평균 출력 토큰 수치가 필요하면, Artificial Analysis의 **Q3 2025 Highlights**에서 Artificial Analysis Intelligence Index 기준으로 **비추론 모델 ~14M output tokens**, **추론 모델 ~77M output tokens**라고 제시한다. 이 차트는 본문 **p.35**이며 PDF 뷰어 기준으로는 **15쪽**이다.  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/Q3-2025-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- Artificial Analysis의 **Year-End Edition deep dive**는 한 단계 더 나아가, **"more output tokens doesn’t translate to higher intelligence; intelligence is more driven by using various tools effectively"**라고 적는다. 이 문장은 본문 **p.20**이며 PDF 뷰어 기준으로는 **18쪽**이다.
- 따라서 "좋은 모델 하나 쓰면 끝"이 아니라, **제한된 예산 안에서 작은 모델의 행동을 얼마나 잘 설계할 수 있는가**가 바로 prompting의 실무적 의미가 된다.

#### 이 장에서 보여주고 싶은 실제 문제
- **품질 문제**: 같은 user request라도 system / developer prompt가 달라지면 결과의 정확성, 형식 준수, 환각, 누락이 달라진다.
- **비용 문제**: 비싼 reasoning model이 아니라도, prompt를 잘 설계하면 상대적으로 싼 모델에서 꽤 많은 성능을 뽑을 수 있다.
- **agentic intelligence 문제**: agent 문맥에서는 "생각을 길게 많이 했다"보다 **적절한 도구를 골라 쓰고, 필요한 순서대로 호출하고, 결과를 다시 반영하는 능력**이 더 중요해질 수 있다.
- **디버깅 문제**: 실패 원인을 "모델이 멍청해서"로 뭉개면 안 된다. 실제로는 아래 네 갈래를 분리해서 봐야 한다.
  - model capability 부족
  - prompt contract 부족
  - tool wiring / retrieval / runtime 문제
  - eval 설계 문제
- **안전 문제**: prompt는 기능 제어 수단이기도 하지만 공격 표면이기도 하다. prompt injection, system prompt leakage, tool poisoning 같은 문제가 agent에서는 더 직접적으로 나타난다.

#### 강의 오프닝에서 써먹기 좋은 framing
- "프롬프트를 잘 써야 한다"는 말을 **개발자 언어**로 바꾸면, "작은 모델을 production에서 덜 망하게 만드는 명세와 제약을 설계해야 한다"가 된다.
- 사용자가 보기에는 agent가 "도구를 잘 쓰는 똑똑한 시스템"처럼 보여도, 내부적으로는 **낮은 단가 모델 + 긴 context + 여러 tool call + 평가 미흡**이 겹치면 그럴듯한 헛소리가 빠르게 나올 수 있다.
- 여기서 중요한 포인트는 "모델이 틀렸다"가 아니라, **어떤 instruction이 없어서 이런 실패가 발생했는지 설명 가능해야 한다**는 점이다.

#### 여기서 한 번 더 강조할 것: tool instruction도 prompt다
- agent가 잘해야 하는 핵심은 결국 **using various tools effectively**다.
- 그런데 모델은 도구를 "직감"으로 쓰는 것이 아니라, **tool description, tool schema, tool-use policy, stop condition, error handling instruction**을 context 안에서 읽고 행동한다.
- 즉 system prompt만 prompt가 아니라:
  - tool description
  - MCP server가 제공하는 prompt/resource
  - host runtime이 주는 usage rule
  - output contract
  모두가 넓은 의미의 prompt layer다.
- 이 framing을 넣으면 Chapter 2에서 "Prompt의 구조와 종류"를 설명할 때, **tooling instruction도 prompt engineering의 일부**라는 연결이 훨씬 자연스럽다.

#### 케이스 스터디. 네이버 AI 쇼핑 / 스마트스토어 검색 시연
- 네이버 공식 서비스 소개는 `네이버플러스 스토어`와 `AI 쇼핑 가이드`를 **AI 추천 기술 기반의 개인화 상품 추천과 탐색 지원**으로 설명한다.  
  https://www.navercorp.com/service/commerce
- 공식 설명에 따르면, AI 쇼핑 가이드는 **"구체적인 상품 정보를 입력하지 않아도 원하는 상품을 더 쉽게 발견하고 구매할 수"** 있게 돕는 역할에 가깝다.
- 여기서 우리가 수업에서 던질 포인트는 다음이다.
  - 짧고 탐색형인 요청에서는 꽤 그럴듯하게 보일 수 있다.
  - 하지만 **브랜드별 대량 수집 + 통계 + 스펙 비교 + 추천**처럼 긴 workflow를 한 번에 요구하면 흔들릴 수 있다.
- 이것은 "네이버가 나쁘다"는 얘기가 아니라, **대형 서비스도 모든 요청을 frontier reasoning model로 무제한 처리하기 어렵고, 실제 서비스는 prompt / workflow / cost 제약 안에서 타협한다**는 점을 보여주는 시연용 사례다.
- 아래 두 프롬프트를 같은 인터페이스에 넣어서 비교하면:
  - 짧은 요청은 "쇼핑 탐색 assistant"에 가까운 문제
  - 긴 요청은 "시장 조사 + 데이터 수집 + 분석 agent"에 가까운 문제
  라는 차이가 명확히 보인다.

##### 시연용 짧은 요청
```text
32인치 QHD 모니터 추천해줘. 사무용이랑 영상 시청용으로 쓸 거고, 가성비 좋은 모델 위주로 보고 싶어.
```

##### 시연용 긴 요청
```text
나는 32인치 QHD 모니터를 찾고 있어. 한성, LG, 삼성, 알파스캔, 델, 필립스, 뉴싱크 같은 브랜드를 대상으로 각각 검색해서 가격이 낮은 순서부터 높은 순서까지 20개씩 정리해 줘. 그 다음 각 브랜드별 평균 가격, 최소값, 최대값을 계산하고, 각 몇개씩 찾았는지, 너가 찾은 전체 모델들의 개수와 전체 분포, 주사율/패널 종류/밝기/HDR 지원/스피커 유무/베사홀/AS 특징 같은 스펙을 비교하는 표를 만들어 줘. 마지막에는 이 데이터를 바탕으로 진짜 가성비가 좋은 모델을 각 브랜드별로 5개 추천하고, 왜 그 모델이 가격 대비 괜찮은지에 대해 우리가 만든 표와 같이 분석해서 설명해 줘.
```

##### 이 케이스로 수업에서 바로 던질 질문
- 이 요청은 **한 번의 검색 응답**으로 처리해야 하는가, 아니면 **여러 단계 workflow**로 분해해야 하는가?
- 모델이 이 요청을 받았을 때 먼저 해야 하는 행동은 무엇인가?
  - 바로 추천 시작
  - 검색 범위 축소 질문
  - 단계 분해
  - brand / spec / budget 제약 재확인
- 이걸 막연히 "잘 해봐"라고 두지 않고, prompt에서
  - 검색 개수 상한
  - 통계 계산 전 반드시 근거 테이블 생성
  - tool result 밖 내용 추정 금지
  - 범위가 크면 먼저 축소 질문
  같은 규칙을 주면 behavior가 달라질 수 있다.
- 여기서도 메인 논지는 같다. **프롬프트를 잘 짜는 이유는 모델을 예쁘게 말하게 만드는 것이 아니라, 제한된 비용 안에서 agent를 덜 망하게 만들기 위해서다.**

#### prompting 다음에 왜 RLHF / RL이 나오는가
prior vid : what is reinforcement learning : https://www.youtube.com/watch?v=cnoJXmc5-gs 

- prompting은 inference-time 제어다. 즉, **지금 주어진 model policy를 더 잘 유도**하는 방법이다.
- 하지만 agent가 도구를 안정적으로 고르고, 장기 horizon에서 계획을 유지하고, 헛소리 대신 tool result를 신뢰하도록 만드는 문제는 prompting만으로 항상 해결되지 않는다.
- 그래서 실무에서는:
  - tool-use fine-tuning
  - preference learning
  - RLHF / RLAIF
  - 장기 horizon agent RL
  같은 training-time 접근이 뒤따른다.
- 강의에서는 "prompting이 쓸모없다"가 아니라, **prompting이 첫 번째 레버이고, 그래도 안 풀리는 문제를 학습 레이어가 받는다**고 설명하는 것이 좋다.

- 추가적으로 해당 비용 관련한 문제가 있다. 관련해서 간단하게 분석해 놓은 자료가 openweight_agent_cost_report_kor.pdf 이니, 참고하면 좋을 듯 하다.

#### Lab 1 설계 업그레이드
- **실험 질문**: 같은 user request를 넣고, 내부 prompt만 바꾸면 모델의 행동이 얼마나 달라지는가?
- **통제 변수**: user request 동일, temperature 동일, model 동일, tool set 동일
- **변경 변수**: system / developer prompt만 변경
- **비교 대상 예시**
  - Prompt A: 역할만 짧게 주는 naive prompt
  - Prompt B: "반드시 tool을 먼저 쓰라"는 contract-first prompt
  - Prompt C: tool 사용 후 self-check까지 넣은 prompt
- **관찰 항목**
  - task completion
  - format compliance
  - hallucination / omission
  - tool-use honesty
  - latency / token usage
- **실습 구현**
  - `week3/labs/notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb`
  - OpenRouter + `qwen/qwen3-8b`
  - 데모 keyboard catalog tool을 두고, 같은 user request에 대해 prompt A/B/C를 비교
  - 핵심 질문은 "더 길게 썼느냐"가 아니라, **tool usage instruction과 self-check instruction이 실제 행동을 바꾸느냐**다

#### 수업에서 함께 보여주면 좋은 슬라이드 2장
- **슬라이드 1: 성능-가격 frontier**
  - "좋은 모델이 무조건 정답이면 왜 아무 서비스나 frontier reasoning model을 풀로 안 쓰는가?"를 던지기
  - Artificial Analysis **Year-End Edition p.12**의 `~10x tokens/query`, `~20x requests/use`를 먼저 보여주고, 필요하면 **Q3 p.35**의 `~14M vs ~77M output tokens` 차트를 보조로 붙이기
- **슬라이드 2: 같은 모델, 다른 internal prompt**
  - 같은 user request
  - 같은 model
  - 다른 internal prompt
  - 출력 품질 / 형식 / honesty / 비용 차이 비교

#### 이 장에서 꼭 같이 말해 줄 caution
- benchmark 점수는 **초기 후보를 고르는 참고자료**이지, 곧바로 product quality를 보장하지 않는다.
- 벤치마크 자체의 설계와 신뢰성을 의심하기도 한다 -> 단순히 높은 점수를 받는다는 것이, 모델이 헛소리를 할 가능성을 줄일 수 있다는 것일까? -> NOPE! 
- single demo는 **느낌을 주는 데모**이고, benchmark / eval은 **반복 가능한 판단 근거**다.
- 따라서 Chapter 1은 "prompting 감각"으로 끝나면 안 되고, Chapter 8의 harness / eval로 연결되어야 한다.

#### 바로 붙여 넣을 레퍼런스 후보
- Artificial Analysis State of AI: 2025 Year-End Edition  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- Artificial Analysis State of AI Q3 2025  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/Q3-2025-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- Gemma 3 official page  
  https://deepmind.google/models/gemma/gemma-3/
- Qwen3 Technical Report  
  https://arxiv.org/abs/2505.09388
- OpenRouter Gemma 3 12B pricing  
  https://openrouter.ai/google/gemma-3-12b-it
- OpenRouter Qwen3 8B pricing  
  https://openrouter.ai/qwen/qwen3-8b
- SWE-bench Verified  
  https://openai.com/index/introducing-swe-bench-verified/
- OWASP Top 10 for LLM Applications  
  https://owasp.org/www-project-top-10-for-large-language-model-applications/
- Anthropic: Effective context engineering for AI agents  
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

## Chapter 2. Prompt의 구조와 종류
### 먼저 framing을 바꿔서 설명하기
- 이 장을 그냥 `system / user / few-shot / output format` 체크리스트로만 설명하면 아쉽다.
- 더 중요한 질문은 아래 두 가지다.
  - **API / 모델 레벨**에서는 어떤 구조가 실제로 모델에 전달되는가?
  - **프레임워크 / host app 레벨**에서는 이전 대화, tool call 기록, retrieval context, output schema를 어떻게 합성해서 API에 보내는가?
- 즉 이 장의 핵심은 "프롬프트의 종류"보다 **instruction hierarchy + serialization + runtime composition**이다.
- 여기서부터는 `2-1`과 `2-2`로 나눠 설명하는 편이 훨씬 낫다.

### 2-1. API / 모델 레벨에서 prompt는 어떻게 구조화되는가

#### 핵심 메시지
- 사람은 prompt를:
  - system prompt
  - user prompt
  - 예시
  - context
  - tool description
  - output contract
  처럼 따로 생각한다.
- 하지만 API와 모델 입장에서는 이 모든 것이 **role이 붙은 message list**이거나, `system` / `instructions` / `messages`처럼 **구조화된 request body**로 들어간다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text), [Claude Messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages), [Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- 그리고 더 밑단으로 내려가면, 이 구조는 다시 **control token이 포함된 최종 token sequence**로 직렬화되어 next-token prediction의 입력이 된다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure), [HF chat templating](https://huggingface.co/docs/transformers/chat_templating))
- 즉 "결국 긴 문자열"이라는 말은 맞지만, **아무 태그 없는 문자열이 아니라 role/turn/control-token이 들어간 직렬화된 문자열**이라는 점이 중요하다.

#### API / 모델 레벨 흐름 다이어그램
```mermaid
flowchart LR
    A["Human / App intent<br/>raw text, rules, examples, context"] --> B["Framework / host app<br/>split into instructions, history, tools, retrieval, output schema"]
    B --> C{"Provider API shape"}
    C --> C1["OpenAI<br/>instructions + input[]"]
    C --> C2["Anthropic<br/>system + messages[]"]
    C --> C3["Gemini<br/>system_instruction + contents[]"]
    C1 --> D["Role-tagged message list / structured request"]
    C2 --> D
    C3 --> D
    D --> E["Provider formatter / chat template<br/>control tokens, turn markers, tool blocks"]
    E --> F["Tokenizer -> token IDs"]
    F --> G["LLM inference<br/>next-token prediction over serialized sequence"]
```

- 이 그림에서 핵심은 사람이 raw text처럼 생각한 입력도 framework 단계에서 instruction / history / tool / context로 나뉘고, provider가 요구하는 request shape로 재조립된다는 점이다.
- 그리고 모델은 최종적으로 단순 문자열이 아니라, role과 turn 구조가 반영된 직렬화 결과를 token sequence로 받아들인다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))

#### OpenAI 계열에서 확인되는 것
- OpenAI의 최신 공개 Model Spec은 역할별 authority를 명시한다. ([OpenAI Model Spec](https://model-spec.openai.com/2025-10-27.html))
  - `root > system > developer > user > guideline`
  - `assistant`와 `tool`, quoted/untrusted text는 authority가 없거나 낮은 층으로 본다.
  
    - 이걸 회피하기 위한 ( jailbreak ) 프롬프트 공격도 계속되고 있다
      - https://gist.github.com/coolaj86/6f4f7b30129b0251f61fa7baaa881516
      - https://www.instagram.com/p/DWGWVeikofT/?img_index=1&igsh=MWw1MjdnMjhubGJuOQ==


- OpenAI text generation 가이드는 `developer` 메시지가 `user`보다 우선한다고 명시한다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text))
- 같은 문서에서 `instructions` 파라미터는 **현재 응답 생성 요청에만 적용**되고, `previous_response_id`를 쓸 때 이전 turn의 instructions가 자동으로 살아남지 않는다고 설명한다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text))
- OpenAI Python SDK의 generated type도 이 계층을 그대로 반영한다.
  - `EasyInputMessageParam`은 `developer` 또는 `system` role의 instruction이 `user`보다 우선한다고 적는다. ([easy_input_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/responses/easy_input_message_param.py))
  - `ChatCompletionDeveloperMessageParam`은 o1 계열 이후 `developer` 메시지가 예전 `system` 메시지를 대체한다고 적는다. ([chat_completion_developer_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_developer_message_param.py))
  - `ChatCompletionSystemMessageParam`도 "o1 models and newer에서는 developer messages를 사용하라"고 적는다. ([chat_completion_system_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_system_message_param.py))
- `gpt-oss`는 이 구조를 가장 노골적으로 공개한 사례다.
  - 모델 카드는 post-training에서 `System > Developer > User > Assistant > Tool` hierarchy를 사용했다고 밝힌다. ([gpt-oss model card](https://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai_gpt-oss_model_card.pdf))
  - Harmony 포맷 문서는 실제 special token과 message/channel 포맷을 공개한다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [gpt-oss implementation guide](https://developers.openai.com/cookbook/articles/gpt-oss/verifying-implementations))
  - 즉 OpenAI 계열에서는 "계층 개념이 정말 있느냐?"라는 질문에 대해 **있고, 공개 문서와 open model 포맷에서 확인 가능하다**고 답할 수 있다.

#### Anthropic / Claude 계열에서 확인되는 것
- Claude Messages API는 **stateless**하다. ([Claude Messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages))
  - multi-turn conversation에서는 항상 **전체 대화 이력**을 다시 보내야 한다.
  - synthetic `assistant` message도 넣을 수 있다.
- Claude API는 OpenAI와 다르게 `system`을 message role이 아니라 **별도 `system` parameter**로 두는 문맥이 강하다. ([Claude system prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts))
- Anthropic의 prompting best practices는: ([Claude system prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts))
  - `system` parameter로 역할을 설정하고
  - task-specific instruction은 `user` turn에 넣으라고 안내한다.
- Claude의 tool use 문서는 tool schema와 description이 실제 입력 token 비용에 포함된다고 설명하고, client tool 사용 시 `tool_use`와 `tool_result` block으로 agent loop가 형성된다고 설명한다. ([Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))
- 더 흥미로운 포인트는 Anthropic 문서가 **tools를 사용할 때 tool use를 활성화하는 special system prompt가 자동으로 포함된다**고 명시한다는 점이다. ([Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))
  - 즉 API 사용자가 쓴 prompt 외에도, provider가 추가 system behavior를 삽입할 수 있다.
- Anthropic의 release notes는 `claude.ai`와 모바일 앱이 대화 시작 시 자체 system prompt를 사용한다고 공개한다. ([Claude system prompt release notes](https://platform.claude.com/docs/en/release-notes/system-prompts))
  - 다만 이 first-party system prompt는 Claude API에는 그대로 적용되지 않는다고 설명한다.

#### Google Gemini / Gemma 계열에서 확인되는 것
- Gemini API는 `contents`와 `system_instruction`을 분리해서 받는다. ([Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- Google 문서는 SDK의 chat 기능이 그냥 편의 래퍼일 뿐이고, **실제로는 generateContent API를 계속 사용하며 매 턴 전체 대화 이력을 다시 보낸다**고 명시한다. ([Gemini text generation](https://ai.google.dev/gemini-api/docs/text-generation))
- 즉 Gemini에서 흔히 쓰는 SDK chat은 별도 persistent memory가 아니라, **framework/SDK가 history를 모아 다시 보내는 패턴**이다.
- 다만 최신 Gemini 문서에는 `Interactions API`처럼 server-side state를 두고 `previous_interaction_id`로 이어가는 경로도 추가되어 있다. ([Gemini Interactions API](https://ai.google.dev/gemini-api/docs/interactions))
  - 따라서 "Gemini는 무조건 stateless"라고 단정하기보다, **기본 text/chat 패턴은 stateless history replay이고, 일부 API는 provider-managed state를 제공한다**고 정리하는 편이 정확하다.
- 반면 Gemma는 open model 계열답게 prompt structure를 더 직접적으로 드러낸다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))
  - Gemma 문서는 instruction-tuned 모델이 training/inference 모두에서 formatter를 사용한다고 설명한다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))
  - `user`, `model`, `<start_of_turn>`, `<end_of_turn>` control token을 명시한다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))
  - 더 중요한 차이점으로, Gemma IT 모델은 `user`와 `model` 두 role만 지원하고 **별도 `system` role을 지원하지 않는다**고 적는다. ([Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure))
  - system-level instruction은 첫 번째 user turn 안에 직접 넣으라고 설명한다.
- 이 예시는 "system / developer / user hierarchy"가 **모든 모델에서 동일하지 않다**는 점을 보여준다.
  - 어떤 모델은 explicit `system` role을 학습한다.
  - 어떤 모델은 `developer` role까지 둔다.
  - 어떤 모델은 `system` role 없이 instruction을 첫 user turn에 접어 넣는다.

#### 여기서 도출되는 개발자 관점의 결론
- "Prompt의 구조와 종류"는 단순히 문장 유형 분류가 아니라:
  - 어떤 API가 어떤 role/field를 받는지
  - 그 role이 실제 hierarchy를 가지는지
  - 그 구조가 tokenizer/chat template에서 어떤 control token으로 직렬화되는지
  를 같이 봐야 한다.
- 즉 **모델이 role-tagged conversation을 어떻게 학습했는지**를 알아야, 우리가 어느 층에 어떤 instruction을 배치해야 하는지도 감각이 생긴다. ([OpenAI Harmony](https://developers.openai.com/cookbook/articles/openai-harmony), [Gemma prompt structure](https://ai.google.dev/gemma/docs/core/prompt-structure), [HF chat templating](https://huggingface.co/docs/transformers/chat_templating))
- 이때 넓은 의미의 prompt에는 아래도 포함된다.
  - tool description
  - tool schema
  - tool-use policy
  - output contract
  - self-check instruction
  - host rule
  - MCP prompt/resource ([MCP prompts spec](https://modelcontextprotocol.io/specification/2024-11-05/server/prompts), [MCP server concepts](https://modelcontextprotocol.io/docs/learn/server-concepts))

#### API / 모델 레벨 링크 모아보기
- OpenAI Model Spec  
  https://model-spec.openai.com/2025-10-27.html
- OpenAI text generation guide  
  https://developers.openai.com/api/docs/guides/text
- OpenAI Harmony Response Format  
  https://developers.openai.com/cookbook/articles/openai-harmony
- OpenAI gpt-oss implementation guide  
  https://developers.openai.com/cookbook/articles/gpt-oss/verifying-implementations
- OpenAI gpt-oss model card  
  https://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai_gpt-oss_model_card.pdf
- Claude Messages API patterns  
  https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- Claude prompting best practices / role via system prompt  
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts
- Claude tool use overview  
  https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Claude system prompt release notes  
  https://platform.claude.com/docs/en/release-notes/system-prompts
- Gemini API text generation and chat history behavior  
  https://ai.google.dev/gemini-api/docs/text-generation
- Gemini Interactions API and optional server-side state  
  https://ai.google.dev/gemini-api/docs/interactions
- Gemma prompt formatting / system instruction behavior  
  https://ai.google.dev/gemma/docs/core/prompt-structure
- Hugging Face chat templates overview  
  https://huggingface.co/docs/transformers/chat_templating
- MCP prompts spec  
  https://modelcontextprotocol.io/specification/2024-11-05/server/prompts
- MCP server concepts: prompts vs tools vs resources  
  https://modelcontextprotocol.io/docs/learn/server-concepts

### 2-2. 프레임워크 / host app 레벨에서는 prompt를 어떻게 합성하는가

#### 핵심 메시지
- 일반 사용자가 agent에 요청을 보낼 때, 실제로 모델에 그대로 가는 것은 user text 한 줄이 아니다.
- host app / framework는 보통 아래를 한 번에 감싼다.
  - static instruction
  - dynamic instruction
  - previous assistant turns
  - tool call / tool result history
  - retrieval / search / memory context
  - output schema
  - provider-specific metadata
- 그래서 프레임워크 레벨에서는 "prompt 작성"보다 **message graph를 어떻게 합성하고 어떤 provider 형식으로 내보내는가**가 핵심 구현 포인트다. ([ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py), [PydanticAI Agent](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/agent/__init__.py))

#### OpenAI SDK는 무엇을 해 주는가
- OpenAI Python SDK는 비교적 얇은 typed transport layer에 가깝다. ([easy_input_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/responses/easy_input_message_param.py), [chat_completion_developer_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_developer_message_param.py))
- 중요한 점은 SDK 타입 자체가 이미:
  - `developer`
  - `system`
  - `user`
  - `assistant`
  같은 role을 명시적으로 분리하고 있다는 점이다.
- Responses API 쪽에서는 `input=[...]`와 `instructions=...`를 따로 보내는 패턴이 가능하고, SDK 타입도 이를 그대로 반영한다. ([OpenAI text guide](https://developers.openai.com/api/docs/guides/text), [easy_input_message_param.py](https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/responses/easy_input_message_param.py))
- 즉 OpenAI SDK는 hierarchy를 "추론"해 주는 프레임워크라기보다, **OpenAI API가 요구하는 구조를 타입 안정성 있게 표현하는 래퍼**에 가깝다.

#### LangChain은 무엇을 해 주는가
- LangChain은 provider 공통 추상화 계층을 둔다. ([ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py))
  - `SystemMessage`
  - `HumanMessage`
  - `AIMessage`
  - `ToolMessage`
- `ChatPromptTemplate`는 tuple이나 dict (`role`, `content`)를 받아 최종 `BaseMessage` 리스트로 포맷한다. ([ChatPromptTemplate](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py))
- 그런데 provider 차이는 완전히 사라지지 않는다.
- OpenAI adapter 코드를 보면: ([LangChain OpenAI adapter](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/partners/openai/langchain_openai/chat_models/base.py))
  - OpenAI의 `developer` role도 내부적으로는 `SystemMessage`로 받되 `__openai_role__` 같은 추가 metadata로 role을 보존한다. ([LangChain OpenAI adapter](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/partners/openai/langchain_openai/chat_models/base.py))
  - 다시 OpenAI API용 dict로 직렬화할 때 `role=user|assistant|system|developer`와 `tool_calls`를 재구성한다. ([LangChain OpenAI adapter](https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/partners/openai/langchain_openai/chat_models/base.py))
- 즉 LangChain은 **공통 메시지 추상화**를 제공하지만, 실제 provider별 role semantics와 직렬화 규칙은 adapter 코드에 남아 있다.

#### PydanticAI는 무엇을 해 주는가
- PydanticAI는 이 문제를 더 "agent runtime" 관점에서 푼다. ([PydanticAI Agent](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/agent/__init__.py))
- `Agent(...)` 생성자에는 아래가 분리되어 들어간다.
  - `instructions`
  - `system_prompt`
  - `tools`
  - `toolsets`
  - `history_processors`
- 내부 메시지 모델도 `ModelRequest.parts`와 `instructions`를 따로 둔다. ([messages.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/messages.py))
- `InstructionPart`는 static/dynamic을 구분하고, static instruction을 앞에 두어 cache-friendly하게 정렬할 수 있게 설계되어 있다. ([messages.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/messages.py), [_instructions.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_instructions.py))
- `_agent_graph.py`를 보면 base instruction과 toolset instruction을 합친 뒤 message history와 함께 model request를 준비한다. ([_agent_graph.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_agent_graph.py))
- 그리고 provider adapter가 같은 high-level state를 각 provider 형식으로 다르게 mapping한다.
  - OpenAI adapter는 instruction을 `developer` / `system` / `user` role message로 넣거나, Responses API의 `instructions=`와 `input=`로 분리해서 보낸다. ([models/openai.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/openai.py))
  - Anthropic adapter는 instruction을 `system=`으로, 나머지를 `messages=`로 보낸다. ([models/anthropic.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/anthropic.py))
  - Google adapter는 instruction을 `system_instruction=`으로, 나머지를 `contents=`로 보낸다. ([models/google.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/google.py))
- 즉 PydanticAI는 "하나의 agent state"를 유지하면서, **provider마다 다른 prompt surface로 다시 투영**하는 구조를 가진다.

#### 여기서 특히 강조할 포인트: tool instruction도 framework가 합성하는 prompt layer다
- PydanticAI의 `FunctionToolset`은 `instructions`를 따로 받고, 이 instruction은 자동으로 model request에 포함된다. ([toolsets/function.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/toolsets/function.py), [_agent_graph.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_agent_graph.py))
- toolset metadata 중 일부는 모델에 보내지지 않고 앱이 프로그래밍적으로만 사용한다. ([toolsets/function.py](https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/toolsets/function.py))
- 이 차이는 중요하다.
  - 어떤 정보는 model-facing prompt
  - 어떤 정보는 app-only metadata
  로 나눠진다.
- 즉 agent 개발자는 "문장을 잘 쓰는 사람"이 아니라, **어떤 정보를 model에 노출하고 어떤 정보는 runtime 내부에만 남길지 결정하는 사람**에 가깝다.

#### 게이트웨이 / 중간 레이어까지 끼면 더 달라질 수 있다
- OpenRouter 같은 gateway는 OpenAI-style schema를 여러 provider에 normalize한다. ([OpenRouter API overview](https://openrouter.ai/docs/api/reference/overview))
- 문서에 따르면 provider별 custom interface에는 tools/messages를 변환해서 전달하기도 한다. ([OpenRouter API overview](https://openrouter.ai/docs/api/reference/overview))
- 또 message transform/context compression 기능을 켜면 prompt 중간 메시지를 잘라내거나 압축할 수 있다. ([OpenRouter message transforms](https://openrouter.ai/docs/guides/features/message-transforms))
- 즉 실제 production에서는:
  - app framework
  - SDK
  - gateway
  - provider API
  - model formatter
  가 모두 prompt의 최종 모양에 영향을 줄 수 있다.

#### 이 장에서 개발자가 꼭 가져가야 하는 실전 설계 원칙
- **높은 authority 층**에는 가능한 한 안정적이고 오래 가는 규칙을 둔다.
  - persona
  - business rule
  - tool-use contract
  - output schema
- **낮은 authority 층**에는 매 turn 바뀌는 요청과 가변 데이터를 둔다.
  - user request
  - retrieval snippets
  - search results
  - tool outputs
- 특히 retrieval 결과나 웹 문서를 developer/system 층으로 올려 버리면, 단순 참고자료가 아니라 **강한 instruction처럼 취급될 위험**이 있다.
- 따라서 prompt engineering의 실무적 의미는:
  - instruction을 잘 쓰는 일
  - instruction을 **어느 layer에 놓을지 결정하는 일**
  - framework가 그것을 **어떤 request shape로 합성하는지 이해하는 일**
  이 세 가지를 동시에 하는 것이다.

#### 프레임워크 / 코드 레벨 링크 모아보기
- OpenAI Python SDK: Responses input message hierarchy type  
  https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/responses/easy_input_message_param.py
- OpenAI Python SDK: developer message type  
  https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_developer_message_param.py
- OpenAI Python SDK: system message type  
  https://github.com/openai/openai-python/blob/58184ad545ee2abd98e171ee09766f259d7f38cd/src/openai/types/chat/chat_completion_system_message_param.py
- LangChain core: ChatPromptTemplate  
  https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/core/langchain_core/prompts/chat.py
- LangChain OpenAI adapter: role/message serialization  
  https://github.com/langchain-ai/langchain/blob/fd685fb779555756e1ca9fb9b0d95bee97b0602c/libs/partners/openai/langchain_openai/chat_models/base.py
- PydanticAI Agent definition  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/agent/__init__.py
- PydanticAI instruction normalization  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_instructions.py
- PydanticAI instruction/message model  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/messages.py
- PydanticAI agent graph: instruction merge  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/_agent_graph.py
- PydanticAI OpenAI adapter  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/openai.py
- PydanticAI Anthropic adapter  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/anthropic.py
- PydanticAI Google adapter  
  https://github.com/pydantic/pydantic-ai/blob/0cf69c078169b4211a2b5a2841c2450a2f611c64/pydantic_ai_slim/pydantic_ai/models/google.py
- OpenRouter API overview  
  https://openrouter.ai/docs/api/reference/overview
- OpenRouter message transforms  
  https://openrouter.ai/docs/guides/features/message-transforms

### Chapter 2에서 바로 던질 수 있는 정리 문장
- prompt engineering은 더 이상 "system prompt 한 덩어리 잘 쓰기"가 아니다.
- 실제 agent 개발에서는:
  - **모델/API가 허용하는 hierarchy와 role 구조를 이해하고**
  - **framework가 history, tools, context를 어떻게 합성하는지 이해하고**
  - **어떤 instruction을 어떤 layer에 둘지 결정하는 작업**
  이 prompt engineering의 핵심이 된다.


## Chapter 3. Prompt templating
### 먼저 motivation을 분명히 하기
- prompt templating의 핵심 동기는 "멋있어 보여서"가 아니라 **DRY + 재사용성 + runtime variability**다.
- 정적인 한두 개 prompt라면 `txt` / `md` 파일이나 inline string으로도 충분하다.
- 하지만 사용자별 설정, tool on/off, retrieval 결과, few-shot examples, output format switch가 붙기 시작하면 **문자열 이어붙이기만으로 유지보수하기 어려워진다**. ([Jinja intro](https://jinja.palletsprojects.com/en/stable/intro/), [Jinja template designer docs](https://jinja.palletsprojects.com/en/stable/templates/))
- 즉 prompt templating은 "프롬프트도 소프트웨어 자산처럼 재사용하고 조립하자"는 발상이다.

### 3-1. 템플릿 엔진이 필요한 순간
- 같은 지시문을 여러 agent / workflow에서 반복할 때
- 사용자 프로필이나 tenant 설정에 따라 일부 섹션만 켜고 끌 때
- examples를 리스트로 돌려 넣어야 할 때
- `markdown / json / xml`처럼 output contract를 스위치해야 할 때
- 공통 section, partial, macro를 묶어서 prompt 자산을 버전 관리해야 할 때

### 3-2. 템플릿 엔진이 보통 제공하는 기능
- 변수 치환: `{{ variable }}`
- 조건문 / 분기: `{% if ... %}`
- 반복문: `{% for ... %}`
- include / import / partial
- macro / inheritance
- custom filter / test
- whitespace control
- undefined variable 정책
- 일부 엔진에서는 sandbox 또는 logic-less 제약

### 3-3. Jinja2만 있는 것이 아니다
- **Jinja2**: Python 쪽에서 가장 익숙한 범용 텍스트 템플릿 엔진. include, inheritance, macro, custom filter, `StrictUndefined`, sandbox까지 문서화돼 있다. ([Jinja intro](https://jinja.palletsprojects.com/en/stable/intro/), [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/), [Jinja StrictUndefined](https://jinja.palletsprojects.com/en/stable/api/#jinja2.StrictUndefined), [Jinja sandbox](https://jinja.palletsprojects.com/en/stable/sandbox/))
- **Mako**: Python에 더 가까운 표현력과 inheritance/defs를 제공한다. 강력하지만 그만큼 템플릿 안으로 로직이 새어 들어가기 쉽다. ([Mako docs](https://www.makotemplates.org/))
- **Liquid**: Shopify가 만든 템플릿 언어 계열로, end-user가 편집하는 템플릿이나 안전한 제한 문법이 필요할 때 자주 거론된다. ([Shopify Liquid docs](https://shopify.dev/docs/api/liquid))
- **Mustache / Handlebars**: logic-less 혹은 helper 중심 템플릿 계열이다. 복잡한 Python 로직보다 render-only 계약을 강조할 때 좋다. ([Mustache manual](https://mustache.github.io/), [Handlebars guide](https://handlebarsjs.com/guide/))
- **Nunjucks**: JavaScript 쪽의 Jinja-like 엔진이다. 다만 공식 문서가 sandbox 부재를 경고하므로 user-authored template에는 주의가 필요하다. ([Nunjucks templating](https://mozilla.github.io/nunjucks/templating))

### 3-4. 이 장에서 가져가야 할 실무 원칙
- 데이터 shaping은 코드에서 하고, 텍스트 조립만 템플릿에 맡긴다.
- 누락된 변수를 조용히 삼키지 않도록 `StrictUndefined` 같은 실패-빠른 정책을 쓴다. ([Jinja StrictUndefined](https://jinja.palletsprojects.com/en/stable/api/#jinja2.StrictUndefined))
- 반복되는 section은 partial / macro / base template로 뽑는다.
- 템플릿 엔진이 있어도 eval, harness, caching 설계는 별개로 필요하다.
- user-authored template까지 허용하는 제품이라면 범용 엔진보다 Liquid나 logic-less 계열처럼 제한된 surface를 먼저 검토하는 편이 안전하다.
- 실습은 `week3/labs/notebooks/02_prompt_templating_with_jinja2.ipynb`와 `week3/labs/prompts/template_engine_samples/`를 같이 본다.
- 템플릿 자산화 감각을 영상으로 한 번 더 보고 싶다면 추가 영상 레퍼런스도 같이 본다. (https://www.youtube.com/watch?v=OraYXEr0Irg)

## Chapter 4. Prompt caching
### 먼저 framing을 분명히 하기
- prompt caching은 "프롬프트를 잘 쓰는 방법론"이라기보다 **프롬프트를 어떻게 배치하면 비용과 latency가 줄어드는가**의 문제다.
- 핵심은 대부분의 벤더가 **같은 prefix가 반복될 때** prefill 계산을 재사용한다는 점이다.
- 따라서 이 장의 질문은 세 가지다.
  - 어떤 조건에서 cache hit가 나는가?
  - cache hit가 나면 왜 비용과 latency가 줄어드는가?
  - OpenAI 말고 Anthropic / Gemini / xAI는 어떤 식으로 이 기능을 제공하는가?

### 4-1. 개발자가 기억해야 할 한 줄 요약
- static prefix는 앞에, dynamic suffix는 뒤에 둔다.
- 같은 내용이라도 **앞부분이 조금만 달라지면** cache hit가 깨질 수 있다.
- 즉 prompt structure는 품질뿐 아니라 **운영 비용과 응답 속도**에도 직접 영향을 준다.

## Chapter 5. Prompting의 역사
- 초기에는 few-shot, instruction, soft prompt처럼 **task adaptation**이 중심이었다.
- 이후 CoT, Self-Consistency, Least-to-Most, Plan-and-Solve, Program-of-Thoughts 같은 **reasoning prompt**가 등장했다.
- 2023년 이후에는 ReAct, Tree of Thoughts, Self-Refine, Reflexion, ReWOO처럼 **planning / acting / verification / self-improvement** 흐름으로 확장되었다.
- 최근에는 APE, Self-Discover, DSPy처럼 **prompt/program optimization**으로 관심이 이동하고 있다.

## Chapter 6. 논문들은 어떻게 좋은 prompt를 판단했는가
- 전통적인 prompt 논문 평가는 대체로 **final answer accuracy** 중심이었다.
- 하지만 agent 평가는 **trace, tool-call correctness, state change, latency, cost, safety**까지 함께 본다.
- 따라서 논문을 읽을 때는 baseline, benchmark, metric, ablation과 함께 **무엇을 성공으로 정의했는지**를 먼저 봐야 한다.
- 이 장의 마지막에서는 prompt paper 평가와 AI agent evaluation이 왜 다른지, 그리고 이후에 무엇을 더 봐야 하는지 연결한다.

## Chapter 7. Prompt harness engineering 한 스푼
- dataset
- rubric / grader
- experiment
- failure log
- “이 prompt가 더 좋아 보인다”가 아니라, 어떻게 검증할 수 있는가

## Chapter 8. Prompting의 한계와 학습 레이어
- SFT
- RLHF
- DPO
- Constitutional AI
- prompting만으로 해결되지 않는 선호 / 스타일 / 거절 정책 / 안전 문제

---

# 3. 프롬프트의 구조: 가장 먼저 볼 것

프롬프트를 아래 5개 블록으로 보면 이해가 쉽습니다.

1. **Instruction**  
   무엇을 하라는가

2. **Context**  
   어떤 배경정보를 참고해야 하는가

3. **Constraint**  
   무엇을 하면 안 되는가 / 어떤 제약이 있는가

4. **Output Contract**  
   어떤 형식으로 결과를 내야 하는가

5. **Done Definition**  
   무엇을 만족하면 “완료”라고 볼 것인가

이 구조를 먼저 잡고 나면, CoT나 ReAct도 “기법 이름”이 아니라  
**이 블록들을 어떻게 더 잘 설계하고 조합할 것인가**로 이해할 수 있습니다.

---

# 4. Prompt의 종류와 control layer

## 4-1. Prompt layer 구분
- **System / Developer prompt**: 모델의 상위 행동 규칙, 우선순위, 정책, 역할
- **User prompt**: 사용자가 현재 요청하는 작업
- **Context prompt**: 문서, 검색 결과, 메모리, retrieved chunk 등
- **Example / Few-shot prompt**: 원하는 형식과 판단 기준을 보여주는 예시
- **Output contract**: JSON, Markdown, 표, 섹션 구조 같은 출력 형식
- **Self-check / critique prompt**: 마지막에 스스로 검토하게 하는 블록

## 4-2. 왜 구분이 중요한가
프롬프트를 하나의 큰 문장으로만 보면:
- 어디가 instruction인지
- 어디가 context인지
- 어디가 output 형식인지
- 어디가 safety / policy인지
를 분리하기 어려워집니다.

프롬프트를 레이어로 나누면:
- 유지보수
- 실험
- A/B 테스트
- caching
- template rendering
이 훨씬 쉬워집니다.

---

# 5. Prompt templating: 재사용성과 runtime variability를 같이 다루기

## 5-1. 왜 하드코딩만으로는 금방 한계가 오는가
소프트웨어 개발에서 함수나 라이브러리를 만드는 이유는 결국 **같은 일을 또 치지 않기 위해서**입니다.  
프롬프트도 크게 다르지 않습니다.

- 같은 system rule을 여러 agent에서 반복해서 쓰고 싶다.
- 사용자별 profile, tenant 설정, language preference가 다르다.
- tool schema는 같지만 어떤 tool block은 특정 상황에서만 넣고 싶다.
- examples는 데이터셋 크기에 따라 여러 개를 loop로 넣고 싶다.
- 출력 형식은 `markdown`, `json`, `xml` 사이를 왔다 갔다 한다.

이 상태에서 모든 prompt를 inline string이나 복붙으로 유지하면:
- 중복이 커지고
- 변경 지점이 흩어지고
- 조건 분기와 예시 반복이 지저분해지고
- 실험 버전 관리가 어려워집니다.

그래서 prompt templating은 "좋은 문장을 쓰는 법"보다 한 단계 아래에서,  
**prompt를 조립 가능한 자산으로 만드는 방법**으로 봐야 합니다. ([Jinja intro](https://jinja.palletsprojects.com/en/stable/intro/), [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/))

## 5-2. 템플릿 엔진 없이도 가능한 것과, 곧 불편해지는 것
가장 단순한 방법은 아래 세 가지입니다.

1. inline hardcoded string
2. `txt` / `md` 파일을 읽어서 그대로 쓰기
3. 파이썬 문자열 포매팅이나 f-string으로 부분 치환하기

이 방식은 빠르게 데모를 만들 때는 충분히 좋습니다.

- `txt` / `md` 파일은 읽기 쉽고 Git diff가 깔끔합니다.
- inline string은 실험이 가장 빠릅니다.
- 간단한 변수 하나둘 정도는 f-string으로도 충분합니다.

하지만 아래가 붙는 순간 템플릿 엔진의 필요성이 커집니다.

- `if user_tier == "enterprise"`처럼 section on/off가 생길 때
- examples를 리스트로 받아 반복 렌더링해야 할 때
- 같은 contract block을 여러 prompt에서 공유해야 할 때
- partial / include / macro가 필요할 때
- 공통 base template와 agent별 override가 필요할 때

즉 템플릿 엔진은 "문자열을 더 화려하게 만들기 위한 도구"가 아니라,  
**prompt를 구조적으로 재사용하기 위한 최소 자동화 계층**에 가깝습니다.

## 5-3. 템플릿 엔진이 실제로 제공하는 기능
Jinja2 같은 범용 텍스트 템플릿 엔진은 보통 아래 기능을 제공합니다. ([Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/))

- 변수 치환: `{{ variable }}`
- 조건문: `{% if %}`
- 반복문: `{% for %}`
- include / import
- macro
- inheritance
- custom filter / test
- whitespace control
- undefined variable 정책

프롬프트 엔지니어링 관점에서 특히 중요한 것은 아래 세 가지입니다.

1. **조건문**
   context가 없으면 관련 section을 아예 빼고, output format이 `json`이면 contract를 JSON 전용으로 바꾸는 식의 분기가 가능해집니다.

2. **반복문**
   few-shot examples, tool list, constraints, allowed sources를 데이터 구조에서 바로 렌더링할 수 있습니다.

3. **partial / macro / inheritance**
   "공통 grounding rule", "공통 output contract", "공통 refusal policy"를 여러 prompt에서 재사용할 수 있습니다.

결국 이 기능들은 prompt를 "한 덩어리 글"에서  
**조립 가능한 component 집합**으로 바꾸는 데 쓰입니다.

## 5-4. Jinja2를 Week 3에서 기준 예시로 쓰는 이유
Jinja2는 Python 생태계에서 가장 익숙한 텍스트 템플릿 엔진 중 하나고,  
prompt 실습에 필요한 기능이 거의 다 들어 있습니다.

- 텍스트 파일 기반으로 관리하기 쉽다. ([Jinja intro](https://jinja.palletsprojects.com/en/stable/intro/))
- 변수 / 조건 / 반복 / include / import / macro / inheritance가 잘 문서화돼 있다. ([Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/))
- 누락된 변수를 바로 터뜨리는 `StrictUndefined`를 제공한다. ([Jinja StrictUndefined](https://jinja.palletsprojects.com/en/stable/api/#jinja2.StrictUndefined))
- 필요하면 sandboxed environment도 제공한다. ([Jinja sandbox](https://jinja.palletsprojects.com/en/stable/sandbox/))

특히 `StrictUndefined`는 prompt 작업에서 중요합니다.  
누락된 변수를 조용히 빈 문자열처럼 넘겨 버리면,  
"렌더링은 됐는데 중요한 블록이 빠진 prompt"가 만들어질 수 있기 때문입니다.

즉 실무에서는 보통:
- 데이터 shaping은 Python 코드에서 하고
- Jinja2는 prompt text rendering만 담당하게 두는 편이 안정적입니다.

## 5-5. Jinja2 말고도 어떤 엔진들이 있는가
템플릿 엔진은 하나가 아닙니다. 실무에서는 "누가 템플릿을 작성하느냐"와 "얼마나 강한 로직을 허용하느냐"에 따라 선택이 달라집니다.

- **Jinja2**: Python 앱에서 가장 무난한 기본 선택지. 프롬프트 자산화, partial, macro, inheritance에 적합합니다. ([Jinja intro](https://jinja.palletsprojects.com/en/stable/intro/))
- **Mako**: 더 Python-like하고 강력합니다. 대신 템플릿 안으로 로직이 들어가기 쉬워서 prompt 자체가 프로그램처럼 비대해질 수 있습니다. ([Mako docs](https://www.makotemplates.org/))
- **Liquid**: Shopify가 만든 제한된 템플릿 언어 계열입니다. 사용자가 편집 가능한 템플릿 surface를 열어 줄 때 자주 검토합니다. ([Shopify Liquid docs](https://shopify.dev/docs/api/liquid))
- **Mustache**: logic-less template를 강조합니다. "데이터는 코드에서, 렌더링은 템플릿에서"를 강하게 분리하고 싶을 때 좋습니다. ([Mustache manual](https://mustache.github.io/))
- **Handlebars**: Mustache 위에 helper와 partial 개념을 더한 쪽에 가깝습니다. JS/Node stack에서 많이 보입니다. ([Handlebars guide](https://handlebarsjs.com/guide/))
- **Nunjucks**: JS 쪽의 Jinja-like 엔진입니다. 다만 공식 문서가 sandbox 부재를 경고하므로 user-authored template에는 주의가 필요합니다. ([Nunjucks templating](https://mozilla.github.io/nunjucks/templating))

실무 선택 기준은 대체로 이렇습니다.

- Python 백엔드에서 내부 prompt 자산을 관리한다: `Jinja2`
- 더 강한 Python-style 표현력이 꼭 필요하다: `Mako`
- end-user editable template surface를 열어야 한다: `Liquid` 계열 우선 검토
- 로직 없는 render contract를 강제하고 싶다: `Mustache`
- JS stack에서 partial/helper 중심으로 간다: `Handlebars` / `Nunjucks`

## 5-6. 템플릿 엔진을 쓴다고 해서 모든 로직을 템플릿에 밀어 넣으면 안 된다
이 부분이 제일 중요합니다.

템플릿 엔진은 prompt를 재사용 가능하게 만들어 주지만,  
비즈니스 로직까지 템플릿 안으로 밀어 넣으라는 뜻은 아닙니다.

권장되는 분리는 대체로 아래와 같습니다.

- **코드에서 할 일**
  - 사용자 프로필 계산
  - tool 후보 선별
  - retrieval 결과 정제
  - example sampling
  - prompt version 선택

- **템플릿에서 할 일**
  - section 조립
  - optional block on/off
  - example loop
  - format switch
  - 반복되는 문구 재사용

즉 템플릿은 "로직의 본체"가 아니라 **rendering layer**여야 합니다.

## 5-7. Prompt templating과 prompt caching도 연결된다
템플릿을 쓰면 caching-friendly 구조를 만들기도 쉬워집니다.

- static prefix: role, global rule, output contract, stable examples
- dynamic suffix: user query, live context, retrieved snippets

즉 템플릿을 잘 설계하면:
- 재사용성
- 유지보수성
- 실험 편의성
- cache hit 가능성
을 같이 개선할 수 있습니다.

## 5-8. 이번 주 실습에서 볼 것
이번 주에는 아래 두 파일을 같이 보면 됩니다.

- `week3/labs/notebooks/02_prompt_templating_with_jinja2.ipynb`
- `week3/labs/prompts/template_engine_samples/`

노트북에서는:
- inline hardcoded prompt와 template engine 버전을 비교하고
- partial / macro / inheritance / format switch / `StrictUndefined`를 보여주고
- "어디까지 template로 밀어붙일 수 있는지"를 edge case까지 확인합니다.

---

# 6. Prompt caching: 왜 구조가 비용에도 영향을 주는가

## 6-1. 이 장에서 진짜로 말하고 싶은 것
prompt caching은 "프롬프트를 더 잘 쓰기 위한 수사학"이 아닙니다.  
오히려 **같은 prefix를 반복해서 보내는 agent / chat / retrieval workflow에서 비용과 latency를 줄이는 시스템 설계 포인트**에 가깝습니다.

개발자 입장에서 중요한 질문은 아래 세 가지입니다.

1. 어떤 조건에서 cache hit가 나는가
2. hit가 나면 왜 빨라지고 왜 싸지는가
3. 벤더별로 자동/명시적 캐싱 방식이 어떻게 다른가

핵심 직관은 단순합니다.

- system instruction
- long examples
- tool schema
- long static context
- output contract

같은 **반복되는 prefix**를 매 요청마다 다시 prefill 하지 않고 재사용하면,  
prefill 계산량이 줄어들고 그만큼 latency와 비용이 감소합니다.

## 6-2. OpenAI는 prompt caching을 어떻게 설명하는가
OpenAI 문서는 prompt caching을 비용과 latency 최적화 기능으로 아주 직접적으로 설명합니다.

- OpenAI는 prompt caching이 **latency를 최대 80%**, **input token cost를 최대 90%**까지 줄일 수 있다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 같은 문서에서 cache hit는 **exact prefix match**일 때만 가능하다고 명시하고, static content는 앞에 두고 variable content는 뒤에 두라고 권장합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 또한 이미지와 tools도 동일해야 같은 prefix로 취급된다고 적습니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))

OpenAI의 자동 캐싱 조건도 꽤 구체적으로 공개돼 있습니다.

- caching은 **1024 tokens 이상**인 prompt에서 자동으로 활성화됩니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- `usage.prompt_tokens_details.cached_tokens`로 실제 cache hit token 수를 볼 수 있습니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- OpenAI는 요청을 **초기 prefix의 hash** 기준으로 머신에 라우팅하고, 이 hash는 보통 **처음 256 tokens**를 사용하지만 정확한 길이는 모델마다 다를 수 있다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- `prompt_cache_key`를 주면 prefix hash와 함께 라우팅에 반영되어 hit rate를 개선할 수 있다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 또한 OpenAI는 같은 `prompt_cache_key`를 너무 거칠게 재사용하지 말고, **각 unique prefix + key 조합이 분당 15회 이하**가 되도록 granularity를 잡으라고 권장합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))

retention 정책도 문서화돼 있습니다.

- 기본 `in_memory` retention은 보통 **5~10분 inactivity**, 길면 최대 1시간까지 유지된다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 일부 모델은 **24h extended retention**을 지원하고, 이 경우 key/value tensors를 GPU-local storage로 오프로드한다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- OpenAI는 cache가 org 간에 공유되지 않는다고도 명시합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))

가격 측면에서는 모델별 cached input price가 별도로 잡혀 있습니다.

- 예를 들어 `GPT-5.4`는 input이 `$2.50 / 1M tokens`, cached input이 `$0.25 / 1M tokens`입니다. ([OpenAI pricing](https://openai.com/api/pricing/))
- `GPT-5.4 mini`는 `$0.75 -> $0.075`, `GPT-5.4 nano`는 `$0.20 -> $0.02`입니다. ([OpenAI pricing](https://openai.com/api/pricing/))

즉 OpenAI 관점에서 prompt caching은:
- 자동으로 켜지고
- exact prefix match가 필요하고
- 1024+ tokens에서 의미 있게 작동하며
- 같은 prefix를 앞에 몰아 놓을수록 비용과 latency 최적화에 유리하다고 정리할 수 있습니다.

### OpenAI Build Hour 영상이 보강해 주는 포인트
OpenAI의 Build Hour 영상도 같은 메시지를 더 실무적으로 풀어 줍니다. ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))

- 영상은 prompt caching을 **compute reuse**로 설명합니다. 여러 request가 같은 prefix를 공유하면 그 prefix를 다시 fully process 하지 않고, 새로운 suffix 쪽 계산에만 compute를 더 쓴다는 설명입니다. (`03:15~04:04`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- 같은 영상에서 OpenAI는 caching이 **1024 tokens부터 시작**하고, 그 이후는 **128-token blocks** 단위로 확장되며, cache hit에는 **contiguous prefix**가 필요하다고 설명합니다. (`03:45~04:04`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- 또한 시스템 프롬프트, 이미지, 오디오, 메시지처럼 **이전에 보낸 입력 전체를 prefix**로 생각해야 한다고 정리합니다. (`03:30~03:40`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- latency 예시로는 길이 `1024~200,000` tokens 범위의 prompt들을 비교하면서, 짧은 prompt에서는 TTFT 차이가 작지만 긴 prompt에서는 uncached 대비 **약 67% faster**가 나올 수 있다고 설명합니다. (`05:41~06:24`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- pricing / hit-rate 쪽에서는 `prompt_cache_key`가 단순 플래그가 아니라 **prefix hash와 함께 routing group을 세분화하는 수단**이라고 설명하고, 한 coding customer가 이 키를 도입한 뒤 cache hit rate가 **60% -> 87%**로 올라갔다고 소개합니다. (`15:36~16:39`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- 데모에서도 요지는 같습니다. static한 `~2,000-token` 이미지 처리 prompt는 앞에 고정하고, 매번 바뀌는 이미지는 뒤에 두는 식으로 static/dynamic을 분리해야 cache hit를 극대화할 수 있다고 설명합니다. (`12:29~12:43`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))

## 6-3. Anthropic / Gemini / xAI는 어떻게 다른가

### Anthropic / Claude
Anthropic은 OpenAI보다 **더 명시적인 cache control surface**를 제공합니다.

- Anthropic은 automatic caching과 explicit cache breakpoints를 둘 다 제공합니다. top-level `cache_control` 하나로 자동 캐싱을 켜거나, block 단위로 breakpoints를 둘 수 있습니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- 자동 캐싱은 multi-turn conversation에서 마지막 cacheable block까지를 자동으로 이동시키며 따라갑니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- default TTL은 **5 minutes**, 필요하면 `ttl: "1h"`로 **1 hour cache**를 쓸 수 있습니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- 최소 cacheable prompt length는 모델별로 다르며, 예를 들어 Sonnet 4.5 / Opus 4 계열 중 일부는 **1024 tokens**, Sonnet 4.6은 **2048**, Opus 4.5는 **4096**입니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- Anthropic은 `tools -> system -> messages` 순서의 계층을 따라 변경이 invalidate 된다고 문서화합니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- 또한 **up to 4 cache breakpoints**와 **20-block lookback window**를 설명해서, 긴 대화에서 breakpoint 설계를 어떻게 해야 하는지까지 꽤 자세히 다룹니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))

가격 구조도 OpenAI와 다릅니다.

- 5-minute cache write는 **base input의 1.25x**
- 1-hour cache write는 **base input의 2x**
- cache read는 **base input의 0.1x**

라고 Anthropic이 명시합니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [Anthropic pricing docs](https://docs.anthropic.com/en/docs/about-claude/pricing))

예를 들어 Anthropic 가격 페이지는 Claude Opus 4 기준으로:
- base input `$15 / MTok`
- prompt caching write `$18.75 / MTok`
- prompt caching read `$1.50 / MTok`

라고 보여줍니다. ([Anthropic pricing docs](https://docs.anthropic.com/en/docs/about-claude/pricing))

즉 Anthropic은:
- OpenAI보다 더 명시적이고
- prefix 어디까지를 cache할지 개발자가 조절할 수 있으며
- 읽기 비용은 매우 싸지만 write는 무료가 아니라는 점이 특징입니다.

### Google Gemini
Gemini는 **implicit caching**과 **explicit caching**을 구분해서 설명합니다.

- Gemini 2.5+ 모델에는 **implicit caching**이 기본 활성화돼 있고, cache hit가 나면 cost saving을 자동 반영한다고 설명합니다. 다만 explicit caching과 달리 **cost saving guarantee는 없다**고 명시합니다. ([Gemini caching docs](https://ai.google.dev/gemini-api/docs/caching))
- explicit caching은 수동 설정이 필요하지만 **guaranteed cost savings**를 주는 방향으로 설명됩니다. ([Gemini caching docs](https://ai.google.dev/gemini-api/docs/caching))
- Gemini는 common content를 prompt의 beginning에 두고, similar prefix requests를 짧은 시간 안에 보내라고 권장합니다. ([Gemini caching docs](https://ai.google.dev/gemini-api/docs/caching))
- Gemini 문서는 cached content가 결국 **prompt prefix**이며, model은 cached tokens와 normal input tokens를 구분하지 않는다고도 적습니다. ([Gemini caching docs](https://ai.google.dev/gemini-api/docs/caching))
- minimum token threshold는 모델마다 다르며, 예를 들어 Gemini 2.5 Flash는 **1024**, Gemini 2.5 Pro는 **4096**으로 안내합니다. ([Gemini caching docs](https://ai.google.dev/gemini-api/docs/caching))

가격 구조는 모델별로 다르고, explicit caching은 **storage fee**까지 포함됩니다.

- 예를 들어 Gemini pricing 문서는 어떤 모델에서 `Context caching price`와 함께 `$... / 1,000,000 tokens per hour` 형태의 storage price를 별도로 표시합니다. ([Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing))
- 즉 Gemini는 OpenAI/Anthropic과 달리 **cache storage 비용**까지 노출한다는 점이 눈에 띕니다. ([Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing))

정리하면 Gemini는:
- implicit caching과 explicit caching을 분리하고
- implicit은 자동이지만 guarantee가 없고
- explicit은 확실한 savings 대신 storage 개념까지 같이 가져온다는 점이 특징입니다.

### xAI / Grok
xAI는 prompt caching을 **자동 기능**으로 설명하지만, OpenAI보다 대화형 prefix matching 서술이 더 직관적입니다.

- xAI는 consecutive requests가 같은 starting messages를 공유하면 beginning messages를 cache에서 서빙한다고 설명합니다. ([xAI prompt caching docs](https://docs.x.ai/developers/advanced-api-usage/prompt-caching))
- "cache works from the start of your messages array"라고 쓰고, beginning messages가 **exactly match**해야 prefix가 cache hit된다고 설명합니다. ([xAI prompt caching how it works](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works))
- xAI도 faster TTFT와 lower cost를 직접 언급합니다. ([xAI prompt caching docs](https://docs.x.ai/developers/advanced-api-usage/prompt-caching))
- 다만 cache는 **100% guaranteed가 아니고**, eviction이나 routing 때문에 miss가 날 수 있다고 분명히 적습니다. ([xAI prompt caching how it works](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works))
- 그래서 `x-grok-conv-id` 또는 Responses API의 `prompt_cache_key`를 일관되게 쓰라고 권장합니다. ([xAI prompt caching best practices](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices))
- 또한 earlier messages를 수정/삭제/재정렬하지 말고, static content를 앞에 두라고 권장합니다. ([xAI prompt caching best practices](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices))

xAI는 cached prompt tokens가 별도 token category라고 설명합니다.

- docs는 cached prompt tokens를 "served from cache rather than recomputed"라고 설명합니다. ([xAI models and pricing](https://docs.x.ai/developers/models))
- rate limits 문서도 cached prompt tokens는 cached prompt token price로 청구된다고 적습니다. ([xAI rate limits](https://docs.x.ai/developers/rate-limits))

즉 xAI는:
- 자동 캐싱
- exact prefix from start of messages
- stable conversation id로 hit rate 극대화
- eviction/routing으로 인해 best-effort

라는 성격이 강합니다.

## 6-4. 공통점과 차이점 한 번에 정리
세 벤더를 비교하면 패턴은 비슷하지만 노출 방식은 다릅니다.

- **OpenAI**: 자동 캐싱 중심, exact prefix match, 1024+ tokens, `prompt_cache_key`, in-memory vs 24h retention
- **Anthropic**: automatic + explicit breakpoints, 5m / 1h TTL, breakpoint 설계와 invalidation 규칙을 매우 자세히 공개
- **Gemini**: implicit vs explicit caching 분리, explicit은 guaranteed savings + storage price
- **xAI**: automatic prefix caching, `x-grok-conv-id` 중심의 best-effort routing 최적화

실무적으로는 모두 같은 교훈으로 수렴합니다.

- static prefix를 앞에 둔다
- 앞부분을 수정하지 않는다
- suffix만 append하는 구조가 유리하다
- usage metadata에서 실제 cached token 수를 본다

## 6-5. 기술적으로는 무엇이 캐시되는가
여기서 중요한 구분이 하나 있습니다.

### A. 생성 중의 KV cache
같은 request 안에서 token을 하나씩 생성할 때,  
모델은 이전 token들의 attention 계산을 매번 처음부터 다시 하지 않기 위해 **KV cache**를 사용합니다.  
이건 autoregressive decoding의 기본 최적화입니다. ([Hugging Face caching](https://huggingface.co/docs/transformers/cache_explanation), [Hugging Face KV cache](https://huggingface.co/docs/transformers/kv_cache))

### B. request 간 prompt caching / context caching
반면 이 장에서 말하는 prompt caching은  
**서로 다른 request 사이에서 같은 prefix의 prefill 결과를 재사용하는 것**에 가깝습니다.

- OpenAI는 extended prompt caching이 **key/value tensors**를 GPU-local storage로 오프로드한다고 공개합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- Hugging Face 문서도 prefix prompt에 대해 KV pairs를 미리 채워 두고 재사용하는 `prefill a cache (prefix caching)` 패턴을 설명합니다. ([Hugging Face KV cache](https://huggingface.co/docs/transformers/kv_cache))

즉 아주 러프하게 말하면:
- decode 단계의 KV cache는 **한 request 안에서의 재사용**
- prompt caching은 **여러 request 사이에서의 prefix 재사용**

입니다.

이 장에서는 이 정도만 이해하면 충분합니다.  
트랜스포머 내부의 attention 수식이나 embedding table 자체를 파고들 필요는 없습니다.

## 6-6. 어디에서 비용을 아끼는가
LLM 추론을 아주 거칠게 나누면 보통 아래 순서로 생각할 수 있습니다.

1. 입력을 token으로 바꾼다
2. 긴 prefix를 한꺼번에 prefill 한다
3. attention layer에서 KV를 만든다
4. 이후 새 token을 decode 한다
5. 최종 응답을 반환한다

prompt caching이 크게 이득을 주는 구간은 보통 **긴 prefix prefill** 쪽입니다.  
매번 같은 instructions, examples, tools, large context를 다시 읽고 계산하는 비용을 줄이기 때문입니다.

아래 그림은 이 장에서 가져가면 되는 수준의 단순화된 개념도입니다.

```mermaid
flowchart LR
    A["Request arrives"] --> B["Tokenize and identify stable prefix"]
    B --> C["Route / lookup cache for the prefix"]
    C --> D{"Exact prefix cache hit?"}
    D -->|Yes| E["Reuse cached prefill / KV state"]
    D -->|No| F["Run full prefill on the prefix"]
    F --> G["Store cacheable prefix state"]
    E --> H["Decode only the new suffix"]
    G --> H
    H --> I["Return response and usage metadata"]
```

핵심은 두 문장으로 끝납니다.

- **같은 prefix를 재계산하지 않을수록 빨라진다.**
- **같은 prefix를 재계산하지 않을수록 입력 비용도 줄어든다.**

## 6-7. 그래서 prompt를 어떻게 배치해야 하는가
결론은 surprisingly simple 합니다.

- system prompt
- long examples
- tool definitions
- large reference docs
- stable output contract

같은 **잘 안 바뀌는 것**은 가능한 앞에 둡니다.

- user query
- request-specific context
- timestamp
- session-specific retrieval snippets
- volatile metadata

같은 **자주 바뀌는 것**은 뒤로 보냅니다.

Anthropic 문서가 "breakpoint를 varying block이 아니라 static prefix의 마지막 block에 두라"고 설명하는 이유도 정확히 이 때문입니다. ([Anthropic prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))

OpenAI와 xAI가 static content를 앞에 두고 exact prefix를 유지하라고 말하는 것도 같은 원리입니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching), [xAI prompt caching best practices](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices))

## 6-8. 이 장에서 가져가야 하는 실전 문장
- prompt caching은 "프롬프트 문장력"이 아니라 **prefix 재사용 설계**의 문제다.
- 벤더별 surface는 달라도, 모두 **stable prefix를 앞에 두라**는 교훈으로 수렴한다.
- prompt 구조를 잘 잡으면 품질만이 아니라 **latency와 cost**도 함께 최적화된다.

---

# 7. Prompting의 역사: 왜 이런 방법론들이 나왔는가

## 7-1. 이 장의 핵심 메시지
- prompting history는 기법 이름을 외우는 장이 아니라, 모델이 어디에서 자주 실패했고 연구자들이 그 실패를 어떤 구조로 보완하려 했는지를 보는 장이다.
- 초기에는 `few-shot / instruction / soft prompt`처럼 task adaptation이 중심이었고, 이후에는 reasoning, planning, acting, verification, self-improvement, prompt/program optimization으로 관심이 이동했다.
- 최신 모델에서는 예전 기법 일부가 기본 능력에 흡수되었지만, decomposition, planning, verification, tool use라는 아이디어 자체는 여전히 agent 설계에 남아 있다.

## 7-2. 2020-2021: few-shot, instruction, soft prompt
- GPT-3는 zero-shot, one-shot, few-shot example만으로도 다양한 NLP task adaptation이 가능하다는 점을 보여 주었다. 여기서 prompt는 "학습 없이 task를 지정하는 인터페이스"로 읽히기 시작했다. ([GPT-3](https://arxiv.org/abs/2005.14165))
- FLAN은 instruction tuning을 통해 unseen task generalization을 높일 수 있다고 보여 주며, prompt engineering의 초점을 "예시를 어떻게 넣나"에서 "instruction format을 어떻게 학습시키나"로 넓혔다. ([FLAN](https://arxiv.org/abs/2109.01652))
- LM-BFF는 small-data classification/regression에서 prompt template와 demonstration selection을 tuning 변수로 다뤘고, Prefix-Tuning은 discrete prompt 대신 continuous soft prompt를 학습하는 방향을 열었다. ([LM-BFF](https://arxiv.org/abs/2012.15723), [Prefix-Tuning](https://arxiv.org/abs/2101.00190))

## 7-3. 2022: reasoning prompt의 본격화
- Chain-of-Thought는 intermediate reasoning step을 few-shot exemplar로 노출하면 arithmetic, commonsense, symbolic reasoning에서 성능이 오를 수 있음을 보여 주었다. ([Chain-of-Thought](https://arxiv.org/abs/2201.11903))
- Zero-shot-CoT는 `Let's think step by step` 같은 간단한 trigger만으로도 reasoning benchmark에서 유사한 효과를 낼 수 있다고 보였다. ([Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916))
- Self-Consistency는 여러 reasoning path를 샘플링해 가장 일관된 답을 고르는 decoding 전략을 제안했고, Least-to-Most는 harder-than-demo generalization을 위해 문제를 더 작은 subproblem으로 분해했다. ([Self-Consistency](https://arxiv.org/abs/2203.11171), [Least-to-Most](https://arxiv.org/abs/2205.10625))
- Program-of-Thoughts는 reasoning 일부를 executable program으로 외부화해 계산 오류를 줄이는 쪽으로 prompt 설계를 확장했다. ([Program of Thoughts](https://arxiv.org/abs/2211.12588))

## 7-4. 2023: prompting이 agentic prompting으로 이동
- ReAct는 reasoning과 acting을 interleave해 QA와 interactive environment를 함께 다루는 prompt 구조를 제안했다. ([ReAct](https://arxiv.org/abs/2210.03629))
- Plan-and-Solve와 Tree of Thoughts는 reasoning을 `plan -> solve` 또는 `search over thoughts` 구조로 재설계하면서 planning/search를 명시적 prompt 절차로 끌어올렸다. ([Plan-and-Solve](https://arxiv.org/abs/2305.04091), [Tree of Thoughts](https://arxiv.org/abs/2305.10601))
- Self-Refine, Reflexion, Chain-of-Verification, ReWOO는 self-feedback, memory, verification, token efficiency까지 고려하면서, prompt를 단일 문장보다 workflow에 가까운 artifact로 바꿨다. ([Self-Refine](https://arxiv.org/abs/2303.17651), [Reflexion](https://arxiv.org/abs/2303.11366), [Chain-of-Verification](https://arxiv.org/abs/2309.11495), [ReWOO](https://arxiv.org/abs/2305.18323))

## 7-5. 2024-2026: handcrafted prompt에서 optimization으로
- Automatic Prompt Engineer는 prompt를 사람이 손으로 고르는 대신 search 대상으로 바꿨고, Self-Discover는 task별 reasoning structure를 모델이 스스로 찾도록 했다. ([Automatic Prompt Engineer](https://openreview.net/forum?id=92gvk82DE-), [Self-Discover](https://arxiv.org/abs/2402.03620))
- DSPy는 prompt, examples, modules를 dataset-level objective로 compile/optimize하는 방향을 열었고, 이 시점부터 prompt engineering은 "좋은 문장을 쓰는 일"보다 "좋은 LM program을 measurable objective에 맞게 최적화하는 일"에 가까워졌다. ([DSPy](https://arxiv.org/abs/2310.03714))

## 7-6. 이 장에서 가져가야 하는 해석
- 초기 prompt 연구의 질문은 주로 "이 모델이 prompt만으로 새 task에 적응하는가"였다.
- reasoning prompt의 질문은 "중간 추론이나 분해 구조를 넣으면 더 어려운 문제를 풀 수 있는가"였다.
- agentic prompting의 질문은 "계획하고, 행동하고, 검증하고, 다시 시도하게 만들 수 있는가"였다.
- 최신 optimization 흐름의 질문은 "좋은 prompt를 감으로 쓰지 말고 objective로 search/compile할 수 있는가"이다.

---

# 8. 논문은 어떻게 “좋은 prompt”를 판단했나

## 8-1. 먼저 결론: prompt paper 평가와 agent 평가는 다르다
- 전통적인 prompt 논문 평가는 보통 같은 모델에 prompt pattern만 바꿔 넣고 final answer accuracy를 비교하는 정적 평가였다.
- 반면 AI agent 평가는 tool-call correctness, trajectory quality, state change, cost, latency, safety, human intervention까지 같이 보는 동적 평가에 가깝다. ([OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/), [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading/))
- AgentBench, GAIA, SWE-bench, BFCL 같은 benchmark는 이런 차이를 잘 보여 준다. ([AgentBench](https://arxiv.org/abs/2308.03688), [GAIA](https://arxiv.org/abs/2311.12983), [SWE-bench](https://arxiv.org/abs/2310.06770), [BFCL](https://openreview.net/forum?id=2GmDdhBdDk))

## 8-2. 논문을 읽을 때 먼저 확인할 5가지
1. **문제 정의**  
   기존 방식의 한계가 무엇이었는가

2. **핵심 아이디어**  
   어떤 prompting pattern을 새로 제안했는가

3. **비교 기준(baseline)**  
   무엇과 비교했는가

4. **benchmark / metric**  
   어떤 데이터셋과 어떤 지표를 썼는가

5. **결과 해석**  
   무엇이 실제로 좋아졌고, 무엇은 아직 해결되지 않았는가

## 8-3. 대표 논문들은 실제로 무엇을 어떻게 평가했는가
- GPT-3는 zero-shot, one-shot, few-shot을 바꿔 가며 translation, QA, cloze, commonsense, arithmetic, 일부 생성 과제를 비교했다. 즉 핵심은 exemplar 수와 template가 held-out task 성능을 얼마나 바꾸는가였다. ([GPT-3](https://arxiv.org/abs/2005.14165))
- FLAN은 instruction tuning 후 unseen task generalization을 봤고, LM-BFF는 small-data 분류에서 template/demonstration selection 효과를 봤으며, Prefix-Tuning은 generation/summarization에서 full fine-tuning 대비 성능과 low-data generalization을 봤다. ([FLAN](https://arxiv.org/abs/2109.01652), [LM-BFF](https://arxiv.org/abs/2012.15723), [Prefix-Tuning](https://arxiv.org/abs/2101.00190))
- CoT, Zero-shot-CoT, Self-Consistency, Least-to-Most, Plan-and-Solve, Program-of-Thoughts는 모두 reasoning benchmark에서 큰 차이를 보였지만, 실제 채점표는 대부분 final answer accuracy였다. ([Chain-of-Thought](https://arxiv.org/abs/2201.11903), [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916), [Self-Consistency](https://arxiv.org/abs/2203.11171), [Least-to-Most](https://arxiv.org/abs/2205.10625), [Plan-and-Solve](https://arxiv.org/abs/2305.04091), [Program of Thoughts](https://arxiv.org/abs/2211.12588))
- ReAct는 HotpotQA와 FEVER 같은 QA뿐 아니라 ALFWorld와 WebShop 같은 interactive environment success도 함께 봤고, Tree of Thoughts는 Game of 24, Creative Writing, Mini Crosswords에서 search 구조의 유효성을 비교했다. ([ReAct](https://arxiv.org/abs/2210.03629), [Tree of Thoughts](https://arxiv.org/abs/2305.10601))
- Self-Refine, Reflexion, Chain-of-Verification, ReWOO는 human preference, pass@1, hallucination reduction, token efficiency, robustness처럼 결과 외의 축을 같이 보기 시작했다. ([Self-Refine](https://arxiv.org/abs/2303.17651), [Reflexion](https://arxiv.org/abs/2303.11366), [Chain-of-Verification](https://arxiv.org/abs/2309.11495), [ReWOO](https://arxiv.org/abs/2305.18323))
- APE, Self-Discover, DSPy로 오면 더 이상 단일 prompt 문장만 비교하지 않고, validation score나 dataset-level objective를 기준으로 prompt/program 전체를 search/compile한다. ([Automatic Prompt Engineer](https://openreview.net/forum?id=92gvk82DE-), [Self-Discover](https://arxiv.org/abs/2402.03620), [DSPy](https://arxiv.org/abs/2310.03714))

## 8-4. 그래서 실무에서는 무엇을 더 봐야 하나
- prompt paper 평가는 대체로 출력 품질 중심이다.
- agent evaluation은 여기에 더해 final outcome, trajectory, tool selection, argument correctness, latency, cost, safety, human review까지 같이 봐야 한다. ([OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/), [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading/))
- 따라서 prompt 하나가 논문 benchmark에서 좋아졌다고 해서, 실제 에이전트 시스템이 그대로 좋아졌다고 결론 내리면 안 된다.

## 8-5. 이 장의 마지막 문장
> prompt paper의 평가는 주로 `출력 품질` 중심이고,  
> AI agent evaluation은 `시스템 전체의 안정적 작업 수행`을 평가한다.

이 뒤에서는 prompt 자체보다 dataset, rubric, grader, trace, failure log, observability를 어떻게 설계할지로 넘어가게 된다.

---

# 9. Prompt harness engineering 한 스푼

이번 주에는 깊게 가지 않고, 아주 실전적으로만 봅니다.

## Prompt harness의 최소 구성
- **Dataset**: 어떤 입력 묶음으로 테스트할 것인가
- **Rubric / Grader**: 무엇을 잘했다고 볼 것인가
- **Experiment**: Prompt A / Prompt B를 같은 입력에 돌려 비교
- **Failure log**: 실패 사례를 모아 다음 수정으로 연결

## 핵심 문장
> Prompt engineering은 좋은 문장을 쓰는 일이고,  
> harness engineering은 그 문장이 실제로 더 좋은지 검증하는 일이다.

---

# 10. Prompting의 한계와 학습 레이어

## 10-1. 왜 prompting만으로는 부족한가
프롬프트만으로는:
- 일관된 스타일 유지
- 장기적 선호 정렬
- 안전한 거절 패턴
- 유해한 요청에 대한 반응
- 사용자의 선호에 맞는 전역 행동
같은 부분을 완전히 통제하기 어렵습니다.

## 10-2. 그래서 등장한 것들
- **SFT (Supervised Fine-Tuning)**  
  사람이 쓴 demonstration으로 모델을 instruction-following하게 맞춤

- **RLHF**  
  사람이 두 응답을 비교/ranking → reward model → RL로 policy 업데이트

- **DPO**  
  reward model + RLHF 파이프라인을 단순화하여 직접 preference optimization

- **Constitutional AI / RLAIF**  
  인간 선호 외에 rule/principle과 AI feedback을 활용

## 이 챕터의 핵심 메시지
> prompting은 inference-time 제어고,  
> RLHF / DPO / Constitutional AI는 training-time 정렬이다.

---

# 11. Lab 설계

## Lab 1. 같은 task, 다른 prompt
### 목표
prompt가 실제 결과를 바꾼다는 것을 체감

### 방식
같은 task에 대해:
- bad prompt
- improved prompt
- few-shot prompt
- self-check prompt
를 비교

### 이번 주 추천 구현
- `week3/labs/notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb`
- 같은 user request + 같은 keyboard catalog tool + 같은 `qwen/qwen3-8b`
- naive / tool-first / tool-first+self-check를 비교
- "더 오래 생각했다"보다 "tool을 더 적절하게 사용했는가"를 중심으로 읽기

### 체크할 것
- 정확성
- 형식 준수
- 환각 여부
- 누락 여부

---

## Lab 2. Jinja2로 prompt 자산화하기
### 목표
프롬프트를 문자열이 아니라 “템플릿 자산”으로 관리하는 감각 익히기

### 방식
- inline hardcoded string 버전
- txt / md 파일 버전
- jinja2 템플릿 버전
을 각각 만들어 비교

### 산출물 예시
- `prompts/base_prompt.j2`
- `examples.json`
- `render_prompt.py`

---

## Lab 3. caching-friendly prompt 구조 만들기
### 목표
정적 prefix와 동적 suffix를 분리하는 구조 연습

### 방식
- instructions / examples / contract를 앞쪽에 두기
- user-specific variables는 뒤쪽에 두기
- 어떤 구조가 cache hit에 유리한지 설명

---

## Lab 4. mini prompt harness
### 목표
좋아 보이는 prompt를 넘어서, 비교 가능한 prompt 실험 만들기

### 방식
- 10~20개 입력으로 작은 eval set 만들기
- rubric 3개 정의: 정확성 / 형식 준수 / 환각 여부
- Prompt A vs B 비교
- 실패 사례 3개 골라 revision note 작성

---

# 12. 참고자료 패키지

## A. 공식 documentation / guide

### OpenAI
- Prompt engineering guide  
  https://developers.openai.com/api/docs/guides/prompt-engineering/

- Prompt guidance for GPT-5.4  
  https://developers.openai.com/api/docs/guides/prompt-guidance/

- Prompting overview  
  https://developers.openai.com/api/docs/guides/prompting/

- Prompt caching  
  https://developers.openai.com/api/docs/guides/prompt-caching/

- Reasoning best practices  
  https://developers.openai.com/api/docs/guides/reasoning-best-practices/

- Working with evals  
  https://developers.openai.com/api/docs/guides/evals/

- Testing Agent Skills Systematically with Evals  
  https://developers.openai.com/blog/eval-skills

- GPT-4.1 Prompting Guide  
  https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide/

- Codex Prompting Guide  
  https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide/

### Anthropic / Claude
- Prompting best practices  
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

- Effective context engineering for AI agents  
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

- Prompt caching  
  https://platform.claude.com/docs/en/build-with-claude/prompt-caching

- Claude Messages API (system parameter 포함)  
  https://platform.claude.com/docs/en/api/messages/create

- Build with Claude / learning hub  
  https://www.anthropic.com/learn/build-with-claude

### Google / Gemini
- Prompt design strategies  
  https://ai.google.dev/gemini-api/docs/prompting-strategies

- Use system instructions  
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/system-instructions

- Context caching  
  https://ai.google.dev/gemini-api/docs/caching

- Gemini 3 thinking / developer guide  
  https://ai.google.dev/gemini-api/docs/gemini-3

---

## B. Prompt templating / serialization / rendering

- Jinja docs  
  https://jinja.palletsprojects.com/en/stable/

- Jinja template designer docs  
  https://jinja.palletsprojects.com/en/stable/templates/

- Hugging Face chat templating  
  https://huggingface.co/docs/transformers/en/chat_templating

- Writing a chat template  
  https://huggingface.co/docs/transformers/en/chat_templating_writing

- OpenAI Harmony article  
  https://developers.openai.com/cookbook/articles/openai-harmony/

---

## C. 논문 (핵심 papers)

### Prompting / reasoning
- Chain-of-Thought Prompting Elicits Reasoning in Large Language Models  
  https://arxiv.org/abs/2201.11903

- Self-Consistency Improves Chain of Thought Reasoning in Language Models  
  https://arxiv.org/abs/2203.11171

- Least-to-Most Prompting Enables Complex Reasoning in Large Language Models  
  https://arxiv.org/abs/2205.10625

- Plan-and-Solve Prompting  
  https://arxiv.org/abs/2305.04091

- Program of Thoughts Prompting  
  https://arxiv.org/abs/2211.12588

- ReAct: Synergizing Reasoning and Acting in Language Models  
  https://arxiv.org/abs/2210.03629

- Tree of Thoughts  
  https://arxiv.org/abs/2305.10601

- Self-Refine  
  https://arxiv.org/abs/2303.17651

### Alignment / learning layer
- Training language models to follow instructions with human feedback (InstructGPT)  
  https://arxiv.org/abs/2203.02155

- Direct Preference Optimization (DPO)  
  https://arxiv.org/abs/2305.18290

- Constitutional AI  
  https://arxiv.org/abs/2212.08073

---

## D. Source / repos

- Anthropic Interactive Prompt Engineering Tutorial  
  https://github.com/anthropics/prompt-eng-interactive-tutorial

- Anthropic courses repo  
  https://github.com/anthropics/courses

- OpenAI evals  
  https://github.com/openai/evals

- ReAct prompting code  
  https://github.com/ysymyth/ReAct

- Hugging Face Transformers  
  https://github.com/huggingface/transformers

- Jinja source repo  
  https://github.com/pallets/jinja

---

## E. Video / course references

### YouTube / recorded talks
- Prompting 101 | Code w/ Claude  
  https://www.youtube.com/watch?v=ysPbXH0LpIE

- Prompting for Agents | Code w/ Claude  
  https://www.youtube.com/watch?v=XSZP9GhhuAc

- OpenAI Prompt Engineering  
  https://www.youtube.com/watch?v=L1h2OdeDKfo

- OpenAI Build Hour: Prompt Caching  
  https://www.youtube.com/watch?v=tECAkJAI_Vk

- Additional prompt templating / prompt asset reference  
  https://www.youtube.com/watch?v=OraYXEr0Irg

### Course / tutorial
- ChatGPT Prompt Engineering for Developers (DeepLearning.AI × OpenAI)  
  https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/

- Anthropic interactive tutorial repo (실습형)  
  https://github.com/anthropics/prompt-eng-interactive-tutorial

---

## F. Benchmark / pricing / security references

### Prompt caching / inference optimization
- OpenAI prompt caching guide  
  https://developers.openai.com/api/docs/guides/prompt-caching

- OpenAI API pricing  
  https://openai.com/api/pricing/

- Anthropic prompt caching  
  https://platform.claude.com/docs/en/build-with-claude/prompt-caching

- Anthropic pricing docs  
  https://docs.anthropic.com/en/docs/about-claude/pricing

- Gemini API caching  
  https://ai.google.dev/gemini-api/docs/caching

- Gemini API pricing  
  https://ai.google.dev/gemini-api/docs/pricing

- xAI prompt caching overview  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching

- xAI prompt caching: how it works  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works

- xAI prompt caching: best practices  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices

- xAI models and pricing  
  https://docs.x.ai/developers/models

- xAI consumption and rate limits  
  https://docs.x.ai/developers/rate-limits

- Hugging Face cache explanation  
  https://huggingface.co/docs/transformers/cache_explanation

- Hugging Face KV cache  
  https://huggingface.co/docs/transformers/kv_cache

### Benchmark / pricing / security

- Artificial Analysis State of AI: 2025 Year-End Edition  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf

- Artificial Analysis State of AI Q3 2025  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/Q3-2025-Artificial-Analysis-State-of-AI-Highlights-Report.pdf

- OpenRouter Gemma 3 12B pricing  
  https://openrouter.ai/google/gemma-3-12b-it

- OpenRouter Qwen3 8B pricing  
  https://openrouter.ai/qwen/qwen3-8b

- Gemma 3 official benchmark page  
  https://deepmind.google/models/gemma/gemma-3/

- Qwen3 Technical Report  
  https://arxiv.org/abs/2505.09388

- SWE-bench Verified  
  https://openai.com/index/introducing-swe-bench-verified/

- OWASP Top 10 for LLM Applications  
  https://owasp.org/www-project-top-10-for-large-language-model-applications/

- Anthropic: Effective context engineering for AI agents  
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents/

# 13. 추천 읽기 순서

## 수업 전 가볍게
1. OpenAI Prompt engineering guide
2. Claude Prompting best practices
3. Gemini Prompt design strategies

## 수업 중 / 직후
1. Jinja docs + HF chat templating
2. CoT / ReAct / InstructGPT 논문 초록
3. Prompt caching docs
4. Evals / harness docs

## 심화
1. Self-Consistency
2. Least-to-Most
3. DPO
4. Constitutional AI

---

# 14. 이번 주 수업에서 가져가야 하는 3문장

1. **프롬프트는 모델에게 말을 잘 거는 기술이 아니라, context를 설계하는 인터페이스다.**
2. **좋은 프롬프트는 구조화되고, 템플릿화되고, 검증 가능해야 한다.**
3. **prompting은 중요하지만, prompting만으로 다 안 되기 때문에 eval / RLHF / DPO 같은 다음 레이어가 등장했다.**
