# Week 3 Glossary: Level 1

> 상태: 작성 완료
> 범위: Week 3 챕터 본문과 실습을 따라가려면 꼭 알아야 하는 핵심 용어

## 이 파일을 읽는 방법

각 항목은 아래 순서로 정리한다.

1. 한국어
2. 영어
3. 쉬운 정의
4. 실제 정의
5. 예시
6. 나온 위치
7. 어떤 맥락에서 나왔는지 / 왜 나왔는지

## 수록 용어

| 표제어 | 영어 | 왜 이 단계에 넣었는가 |
|---|---|---|
| 프롬프트 레이어 | Prompt layers | 입력이 층으로 나뉜다는 감각이 필요 |
| 시스템 / 개발자 / 사용자 프롬프트 | System / Developer / User prompt | 실전 API 구조 이해에 중요 |
| 출력 계약 | Output contract | 결과 형식을 제어하는 핵심 |
| 예시 기반 프롬프트 | Few-shot prompt | Week 3 핵심 기법 |
| 채팅 템플릿 | Chat template | role이 최종 입력으로 직렬화되는 감각을 줌 |
| 템플릿 엔진 / Jinja2 | Template engine / Jinja2 | 실습 핵심 |
| 프롬프트 캐싱 | Prompt caching | 비용과 지연을 줄이는 실전 개념 |
| 평가 | Eval | 프롬프트를 감이 아니라 실험으로 보기 위해 필요 |
| 기준선 / 벤치마크 / 평가 지표 | Baseline / Benchmark / Metric | 논문과 비교 실험을 읽기 위해 필요 |

## 상세

### 프롬프트 레이어

- 한국어: 프롬프트 레이어
- 영어: Prompt layers
- 쉬운 정의: 프롬프트를 한 덩어리로 보지 않고 역할별 층으로 나눠 보는 관점이다.
- 실제 정의: system, developer, user, tool result 같은 입력 블록이 서로 다른 역할을 가진다는 구조적 관점이다.
- 예시: 가장 위에는 전체 규칙, 그 아래에는 개발자 지시, 마지막에는 사용자 요청이 오는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: 프롬프트를 잘 설계하려면 문장을 더하는 것이 아니라 층을 나눠서 생각해야 하기 때문이다.

### 시스템 / 개발자 / 사용자 프롬프트

- 한국어: 시스템 / 개발자 / 사용자 프롬프트
- 영어: System / Developer / User prompt
- 쉬운 정의: 누가 넣은 지시인지에 따라 역할이 다른 입력 층이다.
- 실제 정의: system은 가장 상위 규칙, developer는 앱 설계자 지시, user는 실제 요청을 뜻한다.
- 예시: `반드시 한국어로 답하라`는 system 쪽, `표 형태로 정리해라`는 developer 쪽, `이 문서 요약해 줘`는 user 쪽에 가깝다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: 최신 API 구조를 이해하려면 역할에 따라 입력이 어떻게 나뉘는지 알아야 한다.

### 출력 계약

- 한국어: 출력 계약
- 영어: Output contract
- 쉬운 정의: 답을 어떤 모양으로 내야 하는지 미리 약속하는 것이다.
- 실제 정의: 자유서술 대신 구조, 섹션, 키 이름, 형식을 제한해 파싱 가능하고 일관된 결과를 유도하는 설계다.
- 예시: `요약`, `핵심 포인트`, `위험 요소` 세 섹션으로 답하게 하는 식이다.
- 나온 위치: `week3/week3_notion_study_note.md`
- 맥락 / 왜 나왔는지: 좋은 프롬프트는 내용 지시뿐 아니라 출력의 모양까지 설계한다는 점을 보여 준다.

### 예시 기반 프롬프트

- 한국어: 예시 기반 프롬프트
- 영어: Few-shot prompt
- 쉬운 정의: 먼저 샘플 답안을 보여 주고 비슷하게 하게 만드는 방식이다.
- 실제 정의: 여러 개의 입출력 예시를 넣어 원하는 패턴을 모델이 모방하게 하는 prompting 전략이다.
- 예시: 질문 2개와 모범 답 2개를 먼저 넣은 뒤 새 질문을 붙이는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_01_good_vs_bad_prompts.md`
- 맥락 / 왜 나왔는지: 실제 실험과 논문에서 자주 비교되는 대표 prompting 기법이기 때문이다.

### 채팅 템플릿

- 한국어: 채팅 템플릿
- 영어: Chat template
- 쉬운 정의: role이 있는 메시지들을 모델이 실제 읽는 한 줄 입력으로 바꾸는 틀이다.
- 실제 정의: system, user, assistant 메시지를 special marker와 구분자로 직렬화해 최종 토큰 시퀀스로 만드는 포맷 규칙이다.
- 예시: 보기에는 메시지 목록이지만 실제 모델 입력은 하나의 긴 문자열처럼 만들어지는 경우다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: 프롬프트를 API 화면 그대로 이해하면 실제 모델 입력을 잘못 상상하게 되기 때문이다.

### 템플릿 엔진 / Jinja2

- 한국어: 템플릿 엔진 / Jinja2
- 영어: Template engine / Jinja2
- 쉬운 정의: 자주 쓰는 프롬프트 틀을 재사용하게 해 주는 도구다.
- 실제 정의: 고정 문장과 바뀌는 값들을 분리해 prompt asset을 코드처럼 관리하게 해 주는 렌더링 시스템이다.
- 예시: 사용자 이름이나 task 설명만 바꿔 넣고 나머지 prompt는 재사용하는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_03_prompt_templating.md`, `week3/labs`
- 맥락 / 왜 나왔는지: Week 3 실습이 inline string과 template 자산 관리 차이를 보여 주기 때문이다.

### 프롬프트 캐싱

- 한국어: 프롬프트 캐싱
- 영어: Prompt caching
- 쉬운 정의: 자주 안 바뀌는 앞부분 프롬프트를 다시 계산하지 않게 재사용하는 것이다.
- 실제 정의: 여러 요청 사이에서 공통 prefix를 재활용해 비용과 지연을 줄이는 전략이다.
- 예시: 긴 system prompt와 예시는 고정하고, 마지막 질문만 바뀌는 경우 캐시를 노리는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_04_prompt_caching.md`
- 맥락 / 왜 나왔는지: 실전에서는 좋은 prompt를 만드는 것만큼, 그 prompt를 효율적으로 운영하는 것도 중요하기 때문이다.

### 평가

- 한국어: 평가
- 영어: Eval
- 쉬운 정의: 프롬프트가 진짜 좋아졌는지 시험해 보는 절차다.
- 실제 정의: 정해진 데이터와 기준으로 prompt나 agent의 성능을 반복 측정하는 실험 체계다.
- 예시: 같은 질문 세트를 여러 프롬프트에 돌려 정답률이나 형식 준수율을 비교하는 것이다.
- 나온 위치: `week3/chapter_notes/chapter_06_how_papers_evaluate_prompts.md`
- 맥락 / 왜 나왔는지: 프롬프트를 감으로 고르면 재현이 안 되기 때문에 eval이 필요하다.

### 기준선 / 벤치마크 / 평가 지표

- 한국어: 기준선 / 벤치마크 / 평가 지표
- 영어: Baseline / Benchmark / Metric
- 쉬운 정의: 비교 대상, 시험장, 점수표라고 생각하면 된다.
- 실제 정의: baseline은 비교 기준 모델이나 방법, benchmark는 평가용 데이터셋과 과제, metric은 성능을 숫자로 재는 규칙이다.
- 예시: 기존 prompt를 baseline으로 두고, 같은 benchmark에서 accuracy를 metric으로 재는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_06_how_papers_evaluate_prompts.md`
- 맥락 / 왜 나왔는지: 논문과 실험 노트를 읽을 때 이 세 단어를 구분 못 하면 결과 해석이 꼬인다.

## 출처

- [week3_notion_study_note.md](../../week3/week3_notion_study_note.md)
- [chapter_02_prompt_structure_and_types.md](../../week3/chapter_notes/chapter_02_prompt_structure_and_types.md)
- [chapter_03_prompt_templating.md](../../week3/chapter_notes/chapter_03_prompt_templating.md)
- [chapter_04_prompt_caching.md](../../week3/chapter_notes/chapter_04_prompt_caching.md)
- [chapter_06_how_papers_evaluate_prompts.md](../../week3/chapter_notes/chapter_06_how_papers_evaluate_prompts.md)
