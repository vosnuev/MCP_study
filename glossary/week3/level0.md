# Week 3 Glossary: Level 0

> 상태: 작성 완료
> 범위: Week 3를 읽기 전에 프롬프트 감각을 잡기 위한 가장 쉬운 용어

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
| 프롬프트 | Prompt | Week 3 전체의 출발점 |
| 지시문 | Instruction | 모델에게 무엇을 하라고 하는지 잡기 위해 필요 |
| 예시 | Example | few-shot과 prompt 설계의 가장 쉬운 출발점 |
| 출력 형식 | Output format | 답의 모양을 미리 정한다는 감각이 필요 |
| 문맥 | Context | 프롬프트가 단순 한 문장이 아니라는 점을 이해하기 위해 필요 |

## 상세

### 프롬프트

- 한국어: 프롬프트
- 영어: Prompt
- 쉬운 정의: 모델에게 지금 무엇을 하라고 주는 입력 묶음이다.
- 실제 정의: 지시, 문맥, 예시, 제약, 출력 형식 같은 정보를 포함한 입력 집합이다.
- 예시: `아래 문서를 3줄로 요약해 줘.` 같은 요청이 프롬프트의 일부가 된다.
- 나온 위치: `week3/week3_notion_study_note.md`
- 맥락 / 왜 나왔는지: Week 3 전체가 프롬프트를 어떻게 설계할지 다루는 주차이기 때문이다.

### 지시문

- 한국어: 지시문
- 영어: Instruction
- 쉬운 정의: 모델에게 "무슨 일을 해"라고 말해 주는 부분이다.
- 실제 정의: 모델이 따라야 하는 행동 규칙, 제약, 목표를 담은 문장이나 블록이다.
- 예시: `친절하게 설명해`, `표로 정리해`, `한국어로 답해` 같은 말이다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: 프롬프트 안에서 가장 먼저 역할을 하는 것이 instruction이기 때문이다.

### 예시

- 한국어: 예시
- 영어: Example
- 쉬운 정의: 모델에게 "이런 식으로 하면 돼"라고 보여 주는 샘플이다.
- 실제 정의: few-shot prompting에서 모델이 패턴을 따라 하게 만들기 위해 넣는 입출력 사례다.
- 예시: 질문 하나와 그에 대한 좋은 답변을 미리 보여 주는 것이다.
- 나온 위치: `week3/chapter_notes/chapter_01_good_vs_bad_prompts.md`
- 맥락 / 왜 나왔는지: 단순 지시보다 예시가 있을 때 모델 행동이 더 안정되는 경우가 많아서 중요하다.

### 출력 형식

- 한국어: 출력 형식
- 영어: Output format
- 쉬운 정의: 답을 어떤 모양으로 내놓을지 미리 정해 두는 것이다.
- 실제 정의: bullet list, JSON, 표, 요약문처럼 응답 형태를 제한하거나 유도하는 설계 요소다.
- 예시: `제목 1개, 요약 3줄, 키워드 3개로 답해` 같은 요구다.
- 나온 위치: `week3/week3_notion_study_note.md`
- 맥락 / 왜 나왔는지: 프롬프트는 내용뿐 아니라 결과 모양까지 설계해야 한다는 점을 보여 준다.

### 문맥

- 한국어: 문맥
- 영어: Context
- 쉬운 정의: 모델이 답할 때 같이 보고 있는 정보 묶음이다.
- 실제 정의: instruction, example, 대화 기록, 검색 결과 등 현재 입력에 들어간 정보 전체다.
- 예시: 같은 질문이라도 예시와 제약을 같이 넣으면 결과가 달라진다.
- 나온 위치: `week3/week3_notion_study_note.md`
- 맥락 / 왜 나왔는지: Week 3는 prompt engineering을 더 큰 context engineering의 일부로 설명하기 때문이다.

## 출처

- [week3_notion_study_note.md](../../week3/week3_notion_study_note.md)
- [chapter_01_good_vs_bad_prompts.md](../../week3/chapter_notes/chapter_01_good_vs_bad_prompts.md)
