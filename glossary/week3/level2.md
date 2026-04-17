# Week 3 Glossary: Level 2

> 상태: 작성 완료
> 범위: Week 3를 다 본 뒤 prompt 직렬화와 reasoning 기법까지 확장해서 볼 심화 용어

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
| 구분자 | Delimiter | 프롬프트 블록 경계를 이해하기 위해 필요 |
| 제어 토큰 | Control token | 모델이 실제로 보는 포맷을 이해하기 위해 필요 |
| 정적 접두부 / 동적 접미부 | Static prefix / Dynamic suffix | 템플릿과 캐싱의 연결 지점 |
| KV 캐시 | KV cache | prompt caching과 자주 헷갈리는 개념 |
| 연쇄 사고 | Chain-of-Thought | reasoning prompting의 출발점 |
| ReAct | ReAct | reasoning과 action이 합쳐지는 대표 기법 |
| 자기 일관성 | Self-Consistency | reasoning 경로를 여러 번 샘플링하는 전략 |
| 생각의 나무 | Tree of Thoughts | search 관점의 prompting 기법 |
| 자기 수정 | Self-Refine | iterative refinement 흐름 |
| 감독 미세조정 / RLHF / DPO | SFT / RLHF / DPO | prompting 이후 정렬 단계 이해에 필요 |

## 상세

### 구분자

- 한국어: 구분자
- 영어: Delimiter
- 쉬운 정의: 어디부터 어디까지가 한 덩어리인지 보여 주는 표시다.
- 실제 정의: XML 태그, code fence, section header처럼 입력 블록의 경계를 명확히 하는 포맷 요소다.
- 예시: `<context>...</context>`나 fenced code block 같은 모양이다.
- 나온 위치: `week3/week3_notion_study_note.md`
- 맥락 / 왜 나왔는지: instruction, context, example이 섞일수록 경계 표시가 중요해진다.

### 제어 토큰

- 한국어: 제어 토큰
- 영어: Control token
- 쉬운 정의: 사람보다 모델과 포맷터가 알아보는 특별한 표식이다.
- 실제 정의: role, turn, tool block 같은 구조를 모델 입력 시퀀스 안에서 구분하기 위해 넣는 special token 또는 marker다.
- 예시: system과 user 구간을 구분하는 내부 표식 같은 것이다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: 사람이 보는 메시지 UI와 모델이 실제로 보는 입력은 다를 수 있다는 점을 보여 준다.

### 정적 접두부 / 동적 접미부

- 한국어: 정적 접두부 / 동적 접미부
- 영어: Static prefix / Dynamic suffix
- 쉬운 정의: 거의 안 바뀌는 앞부분과 자주 바뀌는 뒷부분을 나눠 보는 관점이다.
- 실제 정의: system prompt, 긴 예시, tool schema는 prefix에 두고, user query와 검색 결과 같은 변하는 정보는 suffix에 두는 prompt layout 전략이다.
- 예시: 공통 규칙은 앞에 두고, 맨 뒤에 그때그때 질문만 붙이는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_03_prompt_templating.md`
- 맥락 / 왜 나왔는지: prompt caching과 template 설계가 왜 같이 이야기되는지 이해하는 핵심 연결점이다.

### KV 캐시

- 한국어: KV 캐시
- 영어: KV cache
- 쉬운 정의: 모델이 방금 계산한 일부를 같은 요청 안에서 다시 쓰게 해 주는 내부 기억이다.
- 실제 정의: attention 계산에서 만든 key / value를 저장해 토큰 생성 중 이전 계산을 반복하지 않도록 하는 메커니즘이다.
- 예시: 긴 답변을 생성할 때 앞부분 attention을 계속 처음부터 다시 계산하지 않는 것이다.
- 나온 위치: `week3/chapter_notes/chapter_04_prompt_caching.md`
- 맥락 / 왜 나왔는지: prompt caching과 이름이 비슷하지만, request 사이 재사용과 request 안 재사용을 구분해야 하기 때문이다.

### 연쇄 사고

- 한국어: 연쇄 사고
- 영어: Chain-of-Thought, CoT
- 쉬운 정의: 답만 바로 말하지 않고 중간 생각 단계를 드러내며 푸는 방식이다.
- 실제 정의: intermediate reasoning step을 노출하게 만들어 복잡한 문제 해결 성능을 높이려는 prompting 기법이다.
- 예시: 수학 문제를 바로 답하지 않고 계산 순서를 적어 가며 푸는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: prompting 연구가 단순 task adaptation에서 reasoning 보조로 넘어간 대표 사례다.

### ReAct

- 한국어: 리액트
- 영어: ReAct
- 쉬운 정의: 생각만 하지 말고, 중간에 도구나 환경과 상호작용하며 다시 생각하는 방식이다.
- 실제 정의: reasoning과 acting을 번갈아 수행해 외부 정보를 갱신하며 문제를 푸는 agentic prompting 구조다.
- 예시: `생각 -> 검색 -> 다시 생각 -> 답` 순서로 가는 흐름이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: 이후 agent loop와 tool use를 이해하는 다리 역할을 한다.

### 자기 일관성

- 한국어: 자기 일관성
- 영어: Self-Consistency
- 쉬운 정의: 여러 번 풀어 보고 가장 많이 나온 답을 고르는 방식이다.
- 실제 정의: 여러 reasoning path를 샘플링한 뒤 가장 일관된 최종 답을 선택하는 decoding 전략이다.
- 예시: 세 번 풀어서 둘이 같은 답이면 그 답을 고르는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: reasoning 품질이 한 번의 lucky shot만으로 결정되지 않는다는 점을 보여 준다.

### 생각의 나무

- 한국어: 생각의 나무
- 영어: Tree of Thoughts
- 쉬운 정의: 생각 한 줄로 끝내지 않고, 여러 갈래로 펼쳐 보며 탐색하는 방식이다.
- 실제 정의: possible thought를 tree search처럼 확장하고 평가하며 더 좋은 경로를 고르는 reasoning framework다.
- 예시: 가능한 풀이를 몇 갈래 세운 뒤, 더 promising한 갈래만 계속 따라가는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: prompting이 search controller처럼 작동할 수 있다는 관점을 보여 준다.

### 자기 수정

- 한국어: 자기 수정
- 영어: Self-Refine
- 쉬운 정의: 한 번 낸 답을 스스로 다시 보고 고치는 방식이다.
- 실제 정의: 초안 생성 후 critique와 revision 단계를 반복해 품질을 높이는 iterative refinement 전략이다.
- 예시: 초안 작성 -> 스스로 문제점 찾기 -> 수정본 생성의 흐름이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: prompt 연구가 단발성 응답을 넘어서 반복 개선으로 이동하는 흐름을 보여 준다.

### 감독 미세조정 / RLHF / DPO

- 한국어: 감독 미세조정 / 인간 피드백 기반 강화학습 / 직접 선호 최적화
- 영어: SFT / RLHF / DPO
- 쉬운 정의: 프롬프트만으로 안 되는 부분을 모델 자체 학습으로 더 맞추는 방법들이다.
- 실제 정의: labeled data로 미세조정하거나, 인간 선호 데이터를 이용해 모델 응답 경향을 조정하는 정렬 기법들이다.
- 예시: 더 공손하게 답하거나 안전 규칙을 더 잘 따르게 만들기 위해 추가 학습하는 경우다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`
- 맥락 / 왜 나왔는지: prompting의 한계 이후 어떤 층위에서 개선이 이어졌는지 보기 위해 필요하다.

## 출처

- [chapter_02_prompt_structure_and_types.md](../../week3/chapter_notes/chapter_02_prompt_structure_and_types.md)
- [chapter_03_prompt_templating.md](../../week3/chapter_notes/chapter_03_prompt_templating.md)
- [chapter_04_prompt_caching.md](../../week3/chapter_notes/chapter_04_prompt_caching.md)
- [chapter_05_prompting_history.md](../../week3/chapter_notes/chapter_05_prompting_history.md)
