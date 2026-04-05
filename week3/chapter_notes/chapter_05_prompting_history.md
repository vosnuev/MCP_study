# Chapter 5. Prompting의 역사

## 이 장의 핵심 메시지
- prompting history는 "유명한 기법 이름 모음"이 아니라, 모델이 어디에서 자주 실패했고 그 실패를 어떤 프롬프트 구조로 보완하려 했는지의 기록입니다.
- 초기 논문은 주로 `task adaptation`과 `final answer accuracy`를 봤고, 이후에는 `reasoning`, `planning`, `acting`, `self-refinement`, `prompt/program optimization`으로 관심이 확장되었습니다.
- 최신 frontier model에서는 예전 기법 일부가 기본 능력에 흡수되었지만, 분해, 계획, 검증, 도구 사용 같은 아이디어 자체는 여전히 agent 설계에 남아 있습니다.

## 1. 왜 이 역사를 먼저 봐야 하나
- 같은 `prompting`이라는 단어 아래에 전혀 다른 문제가 섞여 있기 때문입니다.
- 초기에는 "학습 없이 task를 얼마나 잘 적응시키나"가 중심이었고, 이후에는 "어려운 문제를 reasoning으로 풀게 할 수 있나", "환경과 상호작용하게 만들 수 있나", "좋은 prompt를 자동으로 찾을 수 있나"가 중심이 되었습니다.
- 그래서 각 방법론은 독립된 요령이 아니라, 특정 병목에 대한 응답으로 읽는 편이 맞습니다.

## 2. 2020-2021: few-shot, instruction, soft prompt의 시대

### GPT-3 / in-context learning
- GPT-3는 zero-shot, one-shot, few-shot example을 prompt 안에 넣는 것만으로도 다양한 task adaptation이 가능하다는 점을 크게 보여 준 출발점입니다. ([GPT-3](https://arxiv.org/abs/2005.14165))
- 여기서 prompt는 "학습 없이 task를 지정하는 인터페이스"로 취급되었고, 평가는 translation, QA, cloze, commonsense, arithmetic, 일부 생성 과제에서 정답률과 human evaluation으로 이루어졌습니다. ([GPT-3](https://arxiv.org/abs/2005.14165))

### FLAN
- FLAN은 prompt를 더 잘 쓰는 것을 넘어서, 다양한 instruction template로 모델을 instruction-tune 하면 보지 못한 task에도 더 잘 일반화할 수 있다고 보여 주었습니다. ([FLAN](https://arxiv.org/abs/2109.01652))
- 즉 focus가 "few-shot exemplar를 어떻게 배치하나"에서 "instruction format 자체를 학습시키면 zero-shot generalization이 좋아지는가"로 이동합니다. ([FLAN](https://arxiv.org/abs/2109.01652))

### LM-BFF
- LM-BFF는 작은 분류 모델 환경에서 prompt template와 demonstration selection을 tuning 변수로 다루며, 작은 데이터 환경에서 prompt 기반 fine-tuning이 일반 fine-tuning보다 유리할 수 있음을 보였습니다. ([LM-BFF](https://arxiv.org/abs/2012.15723))
- 이 시점의 관심사는 "prompt를 독립변수처럼 바꾸면 held-out task metric이 얼마나 달라지는가"였습니다. ([LM-BFF](https://arxiv.org/abs/2012.15723))

### Prefix-Tuning
- Prefix-Tuning은 discrete prompt 문장을 직접 쓰는 대신, 모델 앞에 붙는 continuous soft prompt, 즉 virtual token을 학습하는 방향을 열었습니다. ([Prefix-Tuning](https://arxiv.org/abs/2101.00190))
- 이 방법은 table-to-text generation과 summarization에서 full fine-tuning과 비교되었고, low-data setting과 unseen topic generalization이 중요한 평가 포인트였습니다. ([Prefix-Tuning](https://arxiv.org/abs/2101.00190))

## 3. 2022: reasoning prompt가 본격화된 시기

### Chain-of-Thought (CoT)
- CoT는 few-shot exemplars 안에 intermediate reasoning step을 노출하면 arithmetic, commonsense, symbolic reasoning에서 성능이 좋아질 수 있다고 보여 주었습니다. ([Chain-of-Thought](https://arxiv.org/abs/2201.11903))
- 중요한 점은 reasoning chain이 핵심 아이디어였지만, 실제 scoreboard는 여전히 final answer accuracy였다는 것입니다. ([Chain-of-Thought](https://arxiv.org/abs/2201.11903))

### Zero-shot-CoT
- Zero-shot-CoT는 exemplars 없이도 `Let's think step by step` 같은 간단한 reasoning trigger가 여러 benchmark에서 효과를 낼 수 있다고 보였습니다. ([Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916))
- 즉 CoT가 "예시를 많이 준비해야 하는 기술"에서 "reasoning mode를 켜는 prompt pattern"으로 확장됩니다. ([Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916))

### Self-Consistency
- Self-Consistency는 CoT를 한 번만 뽑지 않고 여러 reasoning path를 샘플링한 뒤, 가장 일관된 답을 고르는 decoding 전략입니다. ([Self-Consistency](https://arxiv.org/abs/2203.11171))
- 따라서 prompt 자체보다도 "reasoning trace distribution을 어떻게 aggregation할 것인가"가 성능 변수가 됩니다. ([Self-Consistency](https://arxiv.org/abs/2203.11171))

### Least-to-Most
- Least-to-Most는 어려운 문제를 더 작은 subproblem으로 분해한 뒤 순서대로 풀게 하여, exemplar보다 더 어려운 문제에도 generalize하도록 유도합니다. ([Least-to-Most](https://arxiv.org/abs/2205.10625))
- 이 논문은 특히 SCAN 같은 compositional generalization benchmark에서 CoT보다 큰 차이를 보여 주며, prompting이 단순 설명 문구가 아니라 decomposition strategy가 될 수 있음을 드러냈습니다. ([Least-to-Most](https://arxiv.org/abs/2205.10625))

### Program-of-Thoughts
- Program-of-Thoughts는 reasoning 일부를 자연어가 아니라 executable program으로 외부화해 계산 오류를 줄이려는 흐름입니다. ([Program of Thoughts](https://arxiv.org/abs/2211.12588))
- 여기서부터 prompting은 "생각을 말하게 하기"에서 "생각과 계산을 분리해 시스템적으로 배치하기"로 이동합니다. ([Program of Thoughts](https://arxiv.org/abs/2211.12588))

## 4. 2023: prompting이 agentic prompting으로 이동

### ReAct
- ReAct는 reasoning과 acting을 interleave하여, 모델이 중간 추론만 하는 것이 아니라 검색·환경 상호작용·행동을 통해 정보를 갱신하도록 만듭니다. ([ReAct](https://arxiv.org/abs/2210.03629))
- 이 논문부터 prompting 논문이 QA accuracy뿐 아니라 interactive environment success rate를 함께 보기 시작합니다. ([ReAct](https://arxiv.org/abs/2210.03629))

### Plan-and-Solve
- Plan-and-Solve는 zero-shot CoT의 missing-step 문제를 줄이기 위해 먼저 계획을 세우고 그 계획에 따라 푸는 구조를 제안했습니다. ([Plan-and-Solve](https://arxiv.org/abs/2305.04091))
- 핵심은 reasoning prompt가 더 길어졌다는 것이 아니라, reasoning을 `plan -> solve` 두 단계로 구조화했다는 점입니다. ([Plan-and-Solve](https://arxiv.org/abs/2305.04091))

### Tree of Thoughts
- Tree of Thoughts는 단일 left-to-right chain 대신 여러 thought path를 탐색하고 self-evaluate하면서 backtracking까지 허용하는 search framing을 제안했습니다. ([Tree of Thoughts](https://arxiv.org/abs/2305.10601))
- 즉 prompting이 점점 planner/search controller에 가까워지는 흐름을 잘 보여 줍니다. ([Tree of Thoughts](https://arxiv.org/abs/2305.10601))

### Self-Refine
- Self-Refine은 같은 모델이 초안을 만들고, 자기 피드백을 쓰고, 다시 수정하는 iterative refinement loop를 제안했습니다. ([Self-Refine](https://arxiv.org/abs/2303.17651))
- 여기서부터 좋은 prompt의 기준이 단일 output quality에서 "수정 루프를 돌렸을 때 실제로 개선되는가"로 넓어집니다. ([Self-Refine](https://arxiv.org/abs/2303.17651))

### Reflexion
- Reflexion은 verbal reinforcement와 episodic memory를 통해 실패 경험을 다음 시도에 반영하는 agentic self-improvement 흐름입니다. ([Reflexion](https://arxiv.org/abs/2303.11366))
- 이 시점부터 prompt는 한 번의 입력 문장이 아니라, 여러 trial 사이에서 누적되는 policy-like artifact로 다뤄집니다. ([Reflexion](https://arxiv.org/abs/2303.11366))

### Chain-of-Verification (CoVe)
- CoVe는 초안 작성 후 verification question을 만들고, 그것을 독립적으로 확인한 뒤 최종 응답을 다시 쓰게 하는 검증 중심 prompting입니다. ([Chain-of-Verification](https://arxiv.org/abs/2309.11495))
- 이 흐름은 hallucination reduction과 self-checking을 prompting 내부 절차로 넣었다는 점에서 중요합니다. ([Chain-of-Verification](https://arxiv.org/abs/2309.11495))

### ReWOO
- ReWOO는 reasoning과 observation을 분리해 prompt/tool overhead를 줄이고 token efficiency를 높이는 agentic prompting 구조를 제안했습니다. ([ReWOO](https://arxiv.org/abs/2305.18323))
- 따라서 2023년 이후 prompt 연구는 품질만이 아니라 tool latency, token consumption, robustness까지 보기 시작합니다. ([ReWOO](https://arxiv.org/abs/2305.18323))

## 5. 2024-2026: handcrafted prompt에서 prompt/program optimization으로

### Automatic Prompt Engineer (APE)
- APE는 prompt를 사람이 한 줄씩 쓰는 대신, instruction candidate를 자동 생성하고 validation score로 고르는 search 문제로 바꾸었습니다. ([Automatic Prompt Engineer](https://openreview.net/forum?id=92gvk82DE-))
- 이 시점부터 좋은 prompt는 "잘 쓴 문장"보다 "objective로 선택된 artifact"에 가까워집니다. ([Automatic Prompt Engineer](https://openreview.net/forum?id=92gvk82DE-))

### Self-Discover
- Self-Discover는 모델이 task별 reasoning structure를 직접 구성하게 하여, CoT보다 더 일반적인 reasoning scaffold를 자동으로 찾도록 했습니다. ([Self-Discover](https://arxiv.org/abs/2402.03620))
- 즉 고정된 template를 손으로 고르는 시대에서, 문제별 reasoning structure를 탐색하는 시대로 넘어갑니다. ([Self-Discover](https://arxiv.org/abs/2402.03620))

### DSPy
- DSPy는 prompt, examples, modules를 dataset-level objective에 맞춰 compile하고 optimize하는 흐름을 열었습니다. ([DSPy](https://arxiv.org/abs/2310.03714))
- 이 관점에서는 prompt engineering이 단일 문자열 작성이 아니라, measurable metric을 기준으로 전체 LM program을 튜닝하는 문제입니다. ([DSPy](https://arxiv.org/abs/2310.03714))

## 6. 지금 우리가 가져가야 하는 해석
- 초기 prompt 연구의 질문은 주로 "이 모델이 prompt만으로 새 task에 적응하는가"였습니다.
- 2022년 reasoning prompt의 질문은 "중간 추론을 드러내면 더 어려운 문제를 풀 수 있는가"였습니다.
- 2023년 agentic prompting의 질문은 "환경과 상호작용하고, 계획하고, 검증하고, 다시 시도하게 만들 수 있는가"였습니다.
- 최근 optimization 흐름의 질문은 "좋은 prompt를 사람이 감으로 쓰지 말고, metric에 맞춰 search/compile할 수 있는가"입니다.

## 7. 이 장을 읽을 때의 주의점
- 최신 reasoning model에서는 explicit CoT 유도가 항상 최선은 아닙니다. 어떤 모델은 숨은 reasoning을 더 잘 쓰고, 노출된 reasoning prompt가 오히려 장황함이나 포맷 불안정을 만들 수 있습니다.
- 그렇다고 오래된 방법들이 무의미해진 것은 아닙니다. decomposition, planning, verification, tool use, self-reflection은 여전히 workflow 설계 패턴으로 남아 있습니다.
- 따라서 이 장은 "이 기법을 그대로 외워 쓰자"가 아니라, 어떤 병목을 어떤 구조적 아이디어로 풀었는지를 보는 장으로 읽는 편이 맞습니다.

## 8. 다음 장으로 연결되는 질문
- 그렇다면 논문들은 이런 prompting method를 실제로 무엇으로 검증했을까요.
- 대부분의 초기 prompt 논문은 여전히 final answer accuracy 중심이었고, 이후에야 interaction success, efficiency, robustness, human preference 같은 축이 붙기 시작했습니다.
- 다음 Chapter 6에서는 각 대표 논문이 실제로 어떤 benchmark와 metric으로 자기 방법을 입증했는지를 구체적으로 봅니다.
