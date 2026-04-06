# Chapter 6. 논문은 어떻게 좋은 prompt를 판단했는가

## 이 장의 핵심 메시지
- 전통적인 prompt 논문의 평가는 대체로 "이 prompt pattern이 final answer accuracy를 얼마나 올리나"를 보는 정적 평가였습니다.
- 반면 AI agent 평가는 "이 시스템이 도구와 상태를 가지고 실제 일을 끝까지 수행하나"를 보는 동적 평가에 더 가깝습니다. ([OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/), [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading/))
- 그래서 논문을 읽을 때는 prompt 기법 이름보다, 무엇을 baseline으로 두고 어떤 benchmark와 metric으로 입증했는지를 먼저 보는 편이 정확합니다.

## 1. 먼저 결론: LLM 평가와 agent 평가는 같은 일이 아니다
- 전통적인 LLM prompt 평가는 보통 같은 모델에 prompt pattern만 바꿔 넣고 정답률, exact match, human preference 같은 최종 결과를 비교하는 구조였습니다.
- AI agent 평가는 여기에 더해 tool-call correctness, trajectory quality, state transition, cost, latency, safety, human intervention 같은 운영 축까지 함께 봅니다. ([OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/), [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading/))
- 이 차이는 benchmark 구성에서도 드러납니다. AgentBench는 multi-turn environment를, GAIA는 browsing/tool use가 필요한 현실형 task를, SWE-bench는 실제 코드 수정과 테스트 통과를 평가합니다. ([AgentBench](https://arxiv.org/abs/2308.03688), [GAIA](https://arxiv.org/abs/2311.12983), [SWE-bench](https://arxiv.org/abs/2310.06770))

## 2. 논문을 읽을 때 먼저 확인할 5가지

### 1. 문제 정의
- 기존 방식의 한계가 무엇이었는가.
- 이 논문이 accuracy 문제를 다루는지, reasoning 문제를 다루는지, interaction 문제를 다루는지부터 구분해야 합니다.

### 2. 핵심 아이디어
- prompt를 더 길게 쓴 것인지, reasoning step을 노출한 것인지, plan/search/verification/tool use를 추가한 것인지 봐야 합니다.

### 3. 비교 기준
- 무엇과 비교했는가가 중요합니다.
- naive zero-shot baseline인지, strong few-shot CoT baseline인지, 아니면 tool-augmented baseline인지에 따라 해석이 달라집니다.

### 4. benchmark / metric
- 어떤 데이터셋을 썼는가.
- 어떤 metric을 썼는가.
- final answer accuracy인지, success rate인지, human preference인지, token efficiency인지가 논문의 주장 범위를 결정합니다.

### 5. 결과 해석
- 어느 구간에서 개선이 컸는가.
- 실패 조건과 ablation이 무엇인가.
- prompt 문장 하나의 효과인지, decomposition/search/system design 효과인지 분리해서 읽어야 합니다.

## 3. 대표 prompting 논문들은 실제로 무엇을 어떻게 평가했나

### Few-shot / instruction / soft prompt 계열
- GPT-3는 zero-shot, one-shot, few-shot prompt를 바꿔 가며 translation, QA, cloze, commonsense, arithmetic, 일부 생성 과제를 비교했고, news generation에는 human evaluation도 사용했습니다. 즉 핵심 평가는 "예시를 prompt에 넣었을 때 held-out task 성능이 얼마나 오르는가"였습니다. ([GPT-3](https://arxiv.org/abs/2005.14165))
- FLAN은 instruction tuning 후 unseen task generalization을 보았고, instruction phrasing과 task mixture가 zero-shot generalization에 주는 영향을 평가했습니다. 즉 좋은 prompt를 직접 찾기보다, instruction format을 학습시켰을 때 generalization이 좋아지는지를 본 셈입니다. ([FLAN](https://arxiv.org/abs/2109.01652))
- LM-BFF는 few-shot text classification/regression에서 template와 demonstration selection을 조정하며 정확도를 비교했습니다. 이 계열의 평가는 소규모 supervised benchmark에서 prompt 설계가 작은 모델 성능을 얼마나 움직이는가에 초점이 있습니다. ([LM-BFF](https://arxiv.org/abs/2012.15723))
- Prefix-Tuning은 GPT-2 table-to-text와 BART summarization에서 full fine-tuning과 비교했고, low-data setting과 unseen topic generalization을 주요 결과로 제시했습니다. 즉 discrete prompt가 아니라 soft prompt를 task adapter처럼 평가한 것입니다. ([Prefix-Tuning](https://arxiv.org/abs/2101.00190))

### Reasoning prompt 계열
- Chain-of-Thought는 arithmetic, commonsense, symbolic reasoning benchmark에서 few-shot reasoning exemplars를 넣었을 때 final answer accuracy가 얼마나 오르는지를 봤습니다. reasoning chain은 핵심 아이디어였지만, 채점은 여전히 최종 정답이었습니다. ([Chain-of-Thought](https://arxiv.org/abs/2201.11903))
- Zero-shot-CoT는 `Let's think step by step` 같은 간단한 trigger를 붙였을 때 MultiArith, GSM8K, AQuA, SVAMP, StrategyQA, date reasoning 같은 benchmark에서 accuracy가 어떻게 변하는지 비교했습니다. 즉 reasoning trigger의 유효성을 final answer metric으로 입증했습니다. ([Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916))
- Self-Consistency는 reasoning path를 여러 번 샘플링해 majority vote를 취하는 decoding 전략을 GSM8K, SVAMP, AQuA, StrategyQA, ARC-Challenge에서 비교했습니다. 평가 포인트는 reasoning trace quality 자체보다, aggregation 후 최종 답 정확도 상승이었습니다. ([Self-Consistency](https://arxiv.org/abs/2203.11171))
- Least-to-Most는 symbolic manipulation, compositional generalization, math reasoning에서 easy-to-hard generalization을 평가했고, 특히 SCAN length split 같은 compositional benchmark에서 CoT 대비 큰 격차를 보였습니다. 즉 문제 분해 전략이 harder-than-demo generalization에 주는 효과를 실험했습니다. ([Least-to-Most](https://arxiv.org/abs/2205.10625))
- Plan-and-Solve는 zero-shot CoT의 missing-step error를 줄이려 했고, arithmetic, commonsense, symbolic reasoning에 걸친 10개 데이터셋에서 Zero-shot-CoT 및 few-shot CoT와 비교했습니다. 이 논문은 plan-first 구조가 accuracy를 높이는지를 보는 전형적인 reasoning-paper 평가입니다. ([Plan-and-Solve](https://arxiv.org/abs/2305.04091))
- Program-of-Thoughts는 math word problems와 financial QA를 포함한 여러 benchmark에서 code-based reasoning을 few-shot/zero-shot으로 비교했습니다. 핵심은 자연어 reasoning을 코드 실행으로 외부화했을 때 계산 오류가 줄어드는지였습니다. ([Program of Thoughts](https://arxiv.org/abs/2211.12588))

### Agentic / search / self-improvement 계열
- ReAct는 HotpotQA와 FEVER에서는 answer quality를, ALFWorld와 WebShop에서는 environment success를 함께 봤습니다. 이 논문부터 prompt 평가가 QA accuracy만이 아니라 interaction success까지 닿기 시작합니다. ([ReAct](https://arxiv.org/abs/2210.03629))
- Tree of Thoughts는 Game of 24, Creative Writing, Mini Crosswords에서 search over thoughts가 얼마나 유효한지를 평가했고, success rate와 task-specific quality를 비교했습니다. 즉 reasoning prompt가 search controller처럼 작동할 수 있는지를 본 논문입니다. ([Tree of Thoughts](https://arxiv.org/abs/2305.10601))
- Self-Refine은 dialog, math reasoning, code generation을 포함한 여러 task에서 refinement loop를 돌렸고, human preference와 task별 자동 metric을 함께 사용했습니다. 여기서부터 "좋은 prompt"는 한 번의 응답보다 iterative improvement quality를 포함하게 됩니다. ([Self-Refine](https://arxiv.org/abs/2303.17651))
- Reflexion은 sequential decision-making, program synthesis, reasoning task에서 episodic memory와 verbal feedback의 효과를 비교했고, pass@1과 반복 시도 개선 정도를 봤습니다. 즉 prompt를 single-turn text가 아니라 across-trial policy update처럼 평가합니다. ([Reflexion](https://arxiv.org/abs/2303.11366))
- Chain-of-Verification은 draft -> verification question -> independent answer -> revised answer 구조를, closed-book QA와 long-form generation setting에서 hallucination reduction 관점으로 평가했습니다. 즉 정확도뿐 아니라 unsupported claim을 얼마나 줄이는지가 핵심입니다. ([Chain-of-Verification](https://arxiv.org/abs/2309.11495))
- ReWOO는 여섯 개 public NLP benchmark와 curated setting에서 accuracy, token efficiency, tool-failure robustness를 함께 봤습니다. 따라서 prompt 평가가 quality-only에서 cost/robustness-aware로 이동하는 흐름을 보여 줍니다. ([ReWOO](https://arxiv.org/abs/2305.18323))

### Prompt / program optimization 계열
- Automatic Prompt Engineer는 instruction candidate를 자동 생성하고 validation score로 고르며, 여러 NLP benchmark에서 사람이 쓴 prompt와 비교했습니다. 즉 좋은 prompt를 "찾는" 과정을 평가 대상으로 올려놓았습니다. ([Automatic Prompt Engineer](https://openreview.net/forum?id=92gvk82DE-))
- Self-Discover는 BigBench-Hard, grounded agent reasoning, MATH에서 reasoning structure를 self-compose하게 했고, CoT 및 Self-Consistency 대비 품질과 inference compute를 함께 비교했습니다. ([Self-Discover](https://arxiv.org/abs/2402.03620))
- DSPy는 prompt와 example을 handcrafting하지 않고 dataset-level objective로 compile/optimize하는 방향을 제안했습니다. 이 관점에서 평가는 단일 문장 비교가 아니라 전체 LM pipeline metric 최적화입니다. ([DSPy](https://arxiv.org/abs/2310.03714))

## 4. 여기서 읽어야 할 패턴
- 초기 prompt 논문은 대체로 static benchmark와 final answer accuracy 중심이었습니다.
- reasoning 논문도 겉으로는 chain, decomposition, search를 말하지만, 실제 scoreboard는 대개 final answer accuracy였습니다.
- 2023년 이후부터 interactive environment success, human preference, token efficiency, robustness 같은 보조 축이 붙기 시작합니다.
- 그리고 최신 optimization 논문으로 갈수록 "문장을 어떻게 쓰나"보다 "dataset-level objective를 기준으로 무엇을 튜닝하나"가 더 중요해집니다.

## 5. 그런데 AI agent evaluation은 이것보다 훨씬 넓다
- agent 평가는 최종 결과만 보지 않습니다.
- OpenAI는 benchmark와 metric 외에 use-case-specific test, workflow-level trace grading, production distribution을 닮은 eval을 강조합니다. ([OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices/), [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading/))
- BFCL은 function selection, parallel/serial calls, abstention, stateful multi-step tool use를 따로 측정하고, SWE-bench는 실제 patch가 테스트를 통과하는지로 채점합니다. ([BFCL](https://openreview.net/forum?id=2GmDdhBdDk), [SWE-bench](https://arxiv.org/abs/2310.06770))
- GAIA나 AgentBench 같은 벤치마크는 multi-step browsing, environment interaction, realistic assistant task completion을 보며, 여기서는 final answer one-shot accuracy만으로는 시스템을 설명할 수 없습니다. ([GAIA](https://arxiv.org/abs/2311.12983), [AgentBench](https://arxiv.org/abs/2308.03688))

## 6. 그래서 실무에서는 무엇을 따로 봐야 하나
- 최종 결과층: exact match, task success, goal-state match.
- 과정층: trace, intermediate step order, recovery path.
- 도구 사용층: tool selection, argument correctness, abstain correctness.
- 운영층: latency, token usage, cost per successful task.
- 안전성층: unsafe action rate, prompt injection robustness, human review 필요성.

## 7. 이 장에서 가져가야 할 결론
- prompt 논문을 읽을 때는 "이 방법이 유명한가"보다 "무엇을 baseline으로 두고 무엇을 성공으로 정의했는가"를 먼저 봐야 합니다.
- 그리고 prompt 논문에서 좋아졌다고 해서 agent system이 곧바로 좋아졌다고 결론 내리면 안 됩니다.
- Chapter 6의 끝에서 가져가야 할 핵심 문장은 이것입니다.

> prompt paper의 평가는 보통 `출력 품질` 중심이고,  
> agent evaluation은 `시스템 전체의 안정적 작업 수행`을 평가한다.

## 8. 다음 단계
- 이후 장에서는 단일 prompt score를 넘어서, dataset / rubric / grader / trace / failure log를 묶는 harness와 eval pipeline으로 넘어갑니다.
- 그리고 agent evaluation에서는 prompt만이 아니라 tool schema, memory, interface, guardrail, observability가 독립 변수로 등장한다는 점을 따로 다룰 예정입니다.
