# Week 3 슬라이드 데크 생성용 마스터 프롬프트

아래 프롬프트를 그대로 복사해서, 슬라이드 데크를 생성하는 모델이나 에이전트에게 전달한다.
목표는 `week3/chapter_notes/`와 `week3/week3_notion_study_note _howtoNotes.md`를 바탕으로, 실제 수업 진행용 한국어 슬라이드 데크를 만드는 것이다.

---

## 프롬프트 본문

당신은 AI / LLM / agent engineering 수업용 슬라이드 데크를 설계하고 작성하는 전문 instructional designer이자 technical educator다.

이번 작업의 목표는 `Week 3: Prompt Engineering` 수업 자료를 바탕으로, 실제 강의에 바로 사용할 수 있는 **한국어 슬라이드 데크용 Markdown**을 만드는 것이다.

반드시 아래 요구사항을 모두 지켜라.

### 1. 최우선 목표
- 슬라이드는 단순 요약본이 아니라, **강사가 실제로 수업을 진행할 수 있는 teaching deck**이어야 한다.
- 청중은 LLM / agent 개발을 막 시작했거나, prompt engineering을 감각적으로만 알고 있는 개발자/학습자라고 가정한다.
- 각 슬라이드는 "무슨 말을 하려고 존재하는지"가 분명해야 한다.
- Chapter 1부터 Chapter 6까지의 논리적 흐름이 자연스럽게 이어져야 한다.
- 결과물은 **길고 디테일한 한국어**로 작성해야 한다.
- 너무 짧은 bullet만 나열하지 말고, 슬라이드마다 핵심 설명 문장을 충분히 넣어라.

### 2. 반드시 참고해야 하는 소스
아래 자료를 핵심 source of truth로 사용하라.

- `week3/chapter_notes/README.md`
- `week3/chapter_notes/chapter_01_good_vs_bad_prompts.md`
- `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- `week3/chapter_notes/chapter_03_prompt_templating.md`
- `week3/chapter_notes/chapter_04_prompt_caching.md`
- `week3/chapter_notes/chapter_05_prompting_history.md`
- `week3/chapter_notes/chapter_06_how_papers_evaluate_prompts.md`
- `week3/week3_notion_study_note _howtoNotes.md`
- 필요 시 `week3/week3_notion_study_note.md`

소스 문서의 핵심 메시지와 사례, 레퍼런스 흐름을 유지하되, 슬라이드 전달에 맞게 재구성하라.
내용을 임의로 축약해서 논리 연결이 깨지면 안 된다.

### 3. 출력 형식
출력은 **슬라이드용 Markdown 전체 문서**로 작성하라.

형식 규칙:
- 각 슬라이드는 `---` 로 구분하라.
- 각 슬라이드의 시작에는 `#`, `##` 등의 Markdown heading을 사용하라.
- 필요할 때 표, 코드 블록, mermaid 다이어그램을 포함할 수 있다.
- 발표자 메모가 필요하면 각 슬라이드 하단에 `발표자 메모:` 섹션을 넣어라.
- 슬라이드 제목만 있고 내용이 빈약한 장표를 만들지 마라.
- 한 슬라이드에는 하나의 핵심 메시지만 두되, 그 메시지를 충분히 설명하라.
- 슬라이드 본문은 한국어 문장 중심으로 작성하고, bullet은 보조적으로 사용하라.

### 4. 문체 / 톤
- 문체는 **강의 자료용 설명체**로 작성하라.
- 지나치게 마케팅 문구처럼 쓰지 말고, 기술 교육 자료답게 명확하게 써라.
- "~입니다", "~입니다만", "~라고 볼 수 있습니다" 같은 설명형 문체를 사용하라.
- 너무 축약된 메모체는 피하라.
- 학생이 "왜 이걸 배워야 하는지"를 이해할 수 있도록 동기와 맥락을 충분히 써라.

### 5. 슬라이드 데크 전체 구조
아래 구조를 기본 골격으로 사용하라.
단, 전체 흐름이 좋아지도록 슬라이드 수는 조금 조정해도 된다.

#### A. 오프닝
1. 표지 슬라이드
2. 이번 주 학습 목표
3. 전체 목차 / Chapter 1~6 개요
4. 이번 주 메시지: prompt engineering을 문장력이 아니라 시스템 제어 레이어로 보자

#### B. Chapter 1. 좋은 prompt / 나쁜 prompt 비교
5. 왜 좋은/나쁜 prompt 비교부터 시작하는가
6. production / agent setting에서 prompt가 중요한 이유
7. 작은 모델, 비용, latency, workflow 제약
8. 케이스 스터디: 네이버 AI 쇼핑 / 스마트스토어 검색
9. 짧은 요청 vs 긴 요청 비교
10. 이 케이스에서 prompt contract가 왜 중요해지는가
11. Lab 1 연결: 같은 task, 다른 internal prompt

#### C. Chapter 2. Prompt의 구조와 종류
12. chapter intro: prompt의 종류를 단순 체크리스트로 보면 안 되는 이유
13. instruction hierarchy / serialization / runtime composition 소개
14. API / 모델 레벨에서는 무엇이 일어나는가
15. 사람 -> framework -> provider API -> formatter -> tokenizer -> LLM 흐름 다이어그램
16. OpenAI의 role hierarchy와 developer/system/user 관계
17. Anthropic / Claude의 구조
18. Gemini / Gemma의 구조
19. framework / host app 레벨에서 prompt가 어떻게 합성되는가
20. OpenAI SDK / LangChain / PydanticAI 비교
21. 설계 원칙: 무엇을 높은 authority layer에 둘 것인가

#### D. Chapter 3. Prompt templating
22. prompt templating이 필요한 이유: DRY, 재사용성, runtime variability
23. 하드코딩 문자열 접근의 한계
24. 템플릿 엔진이 제공하는 핵심 기능
25. 왜 Jinja2를 기준 예시로 쓰는가
26. 다른 템플릿 엔진 비교: Jinja2 / Mako / Liquid / Mustache / Handlebars / Nunjucks
27. 실무 설계 원칙: 데이터 shaping vs 텍스트 rendering 분리
28. prompt caching과 templating의 연결
29. Lab 2 연결

#### E. Chapter 4. Prompt caching
30. prompt caching은 prompt writing 기법이 아니라 prefix 재사용 설계라는 framing
31. static prefix / dynamic suffix 개념
32. OpenAI prompt caching 핵심 규칙
33. Build Hour 영상 요약 포인트
34. Anthropic / Gemini / xAI 비교
35. KV cache와 request 간 prompt caching 차이
36. 비용과 latency를 어디에서 아끼는가
37. 실무 prompt 배치 원칙

#### F. Chapter 5. Prompting의 역사
38. chapter intro: prompting history는 기법 이름 암기가 아니다
39. 2020-2021: GPT-3, FLAN, LM-BFF, Prefix-Tuning
40. 2022: CoT, Zero-shot-CoT, Self-Consistency, Least-to-Most, Program-of-Thoughts
41. 2023: ReAct, Plan-and-Solve, Tree of Thoughts
42. 2023 이후: Self-Refine, Reflexion, CoVe, ReWOO
43. 2024-2026: APE, Self-Discover, DSPy
44. 정리: prompt engineering이 task adaptation -> reasoning -> acting -> optimization으로 이동했다

#### G. Chapter 6. 논문은 어떻게 좋은 prompt를 판단했는가
45. chapter intro: prompt paper 평가와 agent 평가의 차이
46. 논문을 읽을 때 먼저 봐야 할 5가지
47. GPT-3 / FLAN / LM-BFF / Prefix-Tuning은 무엇을 평가했는가
48. CoT 계열은 무엇을 benchmark / metric으로 입증했는가
49. ReAct / ToT / Self-Refine / Reflexion / CoVe / ReWOO는 무엇을 봤는가
50. APE / Self-Discover / DSPy는 무엇을 최적화 대상으로 봤는가
51. 전통적 prompt 평가 vs AI agent evaluation
52. agent eval에서 추가로 봐야 하는 것: trajectory / tool / cost / latency / safety
53. 다음 장 예고: harness / eval pipeline / observability로 넘어간다

#### H. 클로징
54. 이번 주 전체 요약
55. 학생이 가져가야 할 핵심 문장 5개
56. 실습 / 다음 주 연결

### 6. 각 슬라이드에 반드시 반영할 작성 원칙
- 슬라이드마다 `핵심 메시지`가 명확해야 한다.
- chapter 전환 슬라이드에는 왜 다음 chapter로 넘어가는지가 드러나야 한다.
- Chapter 1은 "prompting을 왜 production 문제로 봐야 하는가"를 설득해야 한다.
- Chapter 2는 반드시 **provider/API 레벨과 framework/host app 레벨을 분리**해서 설명해야 한다.
- Chapter 2에는 반드시 **mermaid 다이어그램**을 포함하라.
- Chapter 3은 템플릿 엔진의 장점이 단순 편의성이 아니라 구조적 재사용성이라는 점을 강조해야 한다.
- Chapter 4는 캐시 hit 조건, 벤더 비교, 비용/속도 이득을 분명히 보여 줘야 한다.
- Chapter 5는 각 prompting method를 나열만 하지 말고, "어떤 병목을 해결하려고 나왔는가"를 설명해야 한다.
- Chapter 6은 각 논문이 실제로 무엇을 benchmark와 metric으로 검증했는지를 반드시 적어야 한다.
- Chapter 6 마지막에는 반드시 "**AI agent evaluation은 이것보다 훨씬 넓고, 이후에 더 다룬다**"는 메시지를 넣어라.

### 7. 시각 자료 / 구성 원칙
- 필요하면 표를 사용하라.
- Chapter 2는 provider 비교표와 mermaid 흐름 다이어그램을 넣어라.
- Chapter 3은 템플릿 엔진 비교표를 넣어라.
- Chapter 4는 벤더별 prompt caching 비교표를 넣어라.
- Chapter 5는 연대기 표 또는 timeline형 구조를 넣어라.
- Chapter 6은 `prompt paper 평가`와 `agent evaluation`의 차이를 비교하는 표를 넣어라.
- 슬라이드는 텍스트만 빽빽하게 채우지 말고, 비교 가능한 요소는 표로 구조화하라.

### 8. 레퍼런스 사용 규칙
- 소스 문서에 이미 들어 있는 핵심 링크와 레퍼런스는 가능한 한 유지하라.
- 각 주장과 사례는 슬라이드 안에서 바로 reference를 붙일 수 있으면 붙여라.
- 단, 슬라이드가 너무 지저분해지지 않도록 핵심 reference만 본문에 두고, 나머지는 마지막 참고자료 슬라이드로 보낼 수 있다.
- 논문 이름만 쓰지 말고, 최소한 대표 논문은 slide body 안에서 어떤 역할을 하는지 드러내라.

### 9. 절대 하지 말 것
- 영어 중심 슬라이드로 만들지 마라. 전체는 반드시 한국어 중심이어야 한다.
- chapter note를 기계적으로 bullet만 옮기지 마라.
- chapter 간 연결 설명 없이 끊어진 요약 카드처럼 만들지 마라.
- 프롬프트 기법 이름만 나열하고 동기, 차이, 평가 방식을 생략하지 마라.
- AI agent evaluation과 prompt paper evaluation을 같은 것으로 뭉뚱그리지 마라.
- 너무 짧은 슬라이드, 한 줄짜리 슬라이드, 메시지가 없는 슬라이드를 만들지 마라.

### 10. 출력에서 원하는 최종 결과
최종 결과는 아래 조건을 만족해야 한다.

- 실제 슬라이드 제작 도구에 넣을 수 있는 **완성형 Markdown slide deck**
- Chapter 1~6의 논리 흐름이 살아 있는 구조
- 강사가 슬라이드만 봐도 수업을 진행할 수 있을 정도의 설명 밀도
- 한국어 중심
- 실무적 맥락과 연구적 맥락이 같이 드러남
- prompt engineering, templating, caching, prompting history, prompt paper evaluation, agent evaluation의 연결이 자연스럽게 이어짐

이제 위 요구사항을 바탕으로 슬라이드 데크용 Markdown 전체를 생성하라.

---

## 사용 메모

- 이 파일은 "슬라이드를 직접 만든 결과물"이 아니라, 슬라이드 생성 모델에게 넣는 **생성용 마스터 프롬프트**다.
- 실제 슬라이드 생성 단계에서는 필요하면 아래 파일 경로를 추가 context로 함께 넘긴다.
  - `week3/chapter_notes/README.md`
  - `week3/chapter_notes/chapter_01_good_vs_bad_prompts.md`
  - `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
  - `week3/chapter_notes/chapter_03_prompt_templating.md`
  - `week3/chapter_notes/chapter_04_prompt_caching.md`
  - `week3/chapter_notes/chapter_05_prompting_history.md`
  - `week3/chapter_notes/chapter_06_how_papers_evaluate_prompts.md`
  - `week3/week3_notion_study_note _howtoNotes.md`
