# Week 3 Chapter Notes

`week3_notion_study_note _howtoNotes.md`를 원본 소스로 두고, 실제 수업 진행과 복습이 편하도록 챕터별로 다시 나눈 노트입니다.

## 이번 주 목차

### Chapter 1. 좋은 prompt / 나쁜 prompt 비교
- 같은 task라도 prompt contract가 달라지면 결과가 크게 바뀐다는 점을 먼저 체감합니다.
- prompting을 "말을 잘 거는 법"이 아니라, 작은 모델과 제한된 예산 안에서 agent를 덜 망하게 만드는 제어 레이어로 설명합니다.
- 파일: [chapter_01_good_vs_bad_prompts.md](./chapter_01_good_vs_bad_prompts.md)

### Chapter 2. Prompt의 구조와 종류
- prompt를 단순 유형 분류가 아니라 `instruction hierarchy + serialization + runtime composition` 관점에서 봅니다.
- API / 모델 레벨과 프레임워크 / host app 레벨을 분리해서, 실제 request body와 role semantics가 어떻게 달라지는지 정리합니다.
- 파일: [chapter_02_prompt_structure_and_types.md](./chapter_02_prompt_structure_and_types.md)

### Chapter 3. Prompt templating
- DRY, 재사용성, runtime variability 관점에서 템플릿 엔진이 왜 필요한지 설명합니다.
- Jinja2를 기준 예시로 두되, 다른 템플릿 엔진들과 실무 선택 기준도 같이 봅니다.
- 파일: [chapter_03_prompt_templating.md](./chapter_03_prompt_templating.md)

### Chapter 4. Prompt caching
- stable prefix와 dynamic suffix를 어떻게 배치해야 비용과 latency를 줄일 수 있는지 설명합니다.
- OpenAI, Anthropic, Gemini, xAI를 비교하고, KV cache와 request 간 prompt caching을 가볍게 구분합니다.
- 파일: [chapter_04_prompt_caching.md](./chapter_04_prompt_caching.md)

### Chapter 5. Prompting의 역사
- Zero-shot, CoT, ReAct 같은 기법을 "팁 모음"이 아니라 연구 흐름으로 정리합니다.
- 최신 reasoning model에서는 언제 그대로 쓰고, 언제 조심해야 하는지도 같이 봅니다.
- 파일: [chapter_05_prompting_history.md](./chapter_05_prompting_history.md)

### Chapter 6. 논문은 어떻게 좋은 prompt를 판단했는가
- 논문을 읽을 때 무엇을 기준으로 baseline, benchmark, metric, ablation을 봐야 하는지 정리합니다.
- 수업 후반부의 eval / harness 이야기로 자연스럽게 이어지도록 구성합니다.
- 파일: [chapter_06_how_papers_evaluate_prompts.md](./chapter_06_how_papers_evaluate_prompts.md)

## 메모
- Chapter 7 이후 내용은 아직 이 디렉토리로 분리하지 않았습니다.
- 원본 자료는 계속 [../week3_notion_study_note _howtoNotes.md](../week3_notion_study_note%20_howtoNotes.md)에 유지합니다.
