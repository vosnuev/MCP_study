# AI Agent Study Glossary: Level 2 Extended

> 상태: 본문 작성 완료  
> 범위: 1차 단어장을 다 본 뒤 확장해서 읽으면 좋은 심화 용어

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

### 구조 / 운영

| 표제어 | 영어 | 비고 |
|---|---|---|
| 네임스페이스 | Namespace | 많은 도구를 묶는 방식 |
| 지연 로딩 | Deferred loading | 처음부터 모든 도구를 넣지 않는 전략 |
| 하위 에이전트 | Sub-agent / Delegated agent | 역할 분리 구조 |
| 읽기 도구 / 쓰기 도구 | Read tool / Write tool | 위험도 구분 |
| 최소 권한 원칙 | Least privilege | 보안 원칙 |
| 외부 실행기 | External executor | 실제 world state를 바꾸는 주체 |

### 프롬프트 / 직렬화

| 표제어 | 영어 | 비고 |
|---|---|---|
| 구조화된 출력 | Structured output | output contract 심화 |
| 구분자 | Delimiter | 최종 입력 구조 이해에 도움 |
| 제어 토큰 | Control token | 모델 포맷 심화 |
| 정적 접두부 / 동적 접미부 | Static prefix / Dynamic suffix | prompt caching과 연결 |
| KV 캐시 | KV cache | 구현 심화 |
| Harmony | Harmony | 예시 포맷으로 다룸 |

### 연구 / 평가

| 표제어 | 영어 | 비고 |
|---|---|---|
| 연쇄 사고 | Chain-of-Thought (CoT) | 역사 파트 핵심 기법 |
| ReAct | ReAct | agentic prompting 대표 |
| 자기 일관성 | Self-Consistency | reasoning 기법 |
| 단계 분해 | Least-to-Most | reasoning 기법 |
| 계획 후 해결 | Plan-and-Solve | reasoning 기법 |
| 생각의 나무 | Tree of Thoughts | search framing |
| 자기 수정 | Self-Refine | iterative refinement |
| 언어적 반성 | Reflexion | self-improvement 흐름 |
| 감독 미세조정 | SFT | prompting의 한계 이후 |
| 인간 피드백 기반 강화학습 | RLHF | prompting의 한계 이후 |
| 직접 선호 최적화 | DPO | prompting의 한계 이후 |
| 헌법 기반 정렬 | Constitutional AI | 규칙 기반 정렬 |

## 상세

### 네임스페이스

- 한국어: 네임스페이스
- 영어: Namespace
- 쉬운 정의: 비슷한 도구들을 폴더처럼 묶어서 정리하는 방식이다.
- 실제 정의: 기능적으로 가까운 tool들을 이름이나 범주 단위로 구조화해, 모델과 사람이 더 쉽게 찾고 구분하게 만드는 방법이다.
- 예시: `filesystem.read_file`, `filesystem.write_file`, `web.search`처럼 비슷한 도구를 범주별로 묶어 두는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `8-3. 그래서 나오는 전략`
- 맥락 / 왜 나왔는지: 도구가 많아질수록 이름이 비슷해서 잘못 선택하는 문제가 생기므로, tool catalog를 더 읽기 쉽게 만들기 위해 나온다.

### 지연 로딩

- 한국어: 지연 로딩
- 영어: Deferred loading
- 쉬운 정의: 처음부터 전부 보여 주지 않고, 필요할 때만 나중에 불러오는 방식이다.
- 실제 정의: 모든 tool definition을 초기 context에 다 넣지 않고, 현재 요청과 관련된 것만 나중에 동적으로 불러오는 전략이다.
- 예시: 처음 호출에서는 `tool_search`만 주고, 검색이 필요하다고 판단되면 그때 관련 도구 설명만 추가로 넣는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `8-3. 그래서 나오는 전략`, `8-4. Tool calling은 어떻게 발전했는가`
- 맥락 / 왜 나왔는지: context 길이와 tool 선택 복잡도를 줄이기 위해 등장한다. 도구가 너무 많아질 때 중요한 운영 전략이다.

### 하위 에이전트

- 한국어: 하위 에이전트
- 영어: Sub-agent / Delegated agent
- 쉬운 정의: 큰 일을 한 번에 처리하지 않고, 역할을 나눠 작은 담당 에이전트에게 맡기는 방식이다.
- 실제 정의: 특정 역할이나 도메인에 맞춰 분리된 agent가 bounded context 안에서 작업하고, 상위 orchestrator가 이를 조합하는 구조다.
- 예시: 한 에이전트는 문서 검색만, 다른 에이전트는 요약만, 또 다른 에이전트는 코드 수정만 맡게 하는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `8-3. 그래서 나오는 전략`
- 맥락 / 왜 나왔는지: 도구와 책임이 너무 많아지면 한 에이전트가 전부 잘하기 어려우므로, 역할별 분리 전략으로 나온다.

### 읽기 도구 / 쓰기 도구

- 한국어: 읽기 도구 / 쓰기 도구
- 영어: Read tool / Write tool
- 쉬운 정의: 읽기 도구는 정보를 가져오기만 하고, 쓰기 도구는 실제 상태를 바꾼다.
- 실제 정의: read tool은 검색, 조회, 파일 읽기처럼 정보 획득이 목적이고, write tool은 파일 수정, 메일 발송, 일정 생성, 셸 실행처럼 world state를 바꾸는 도구다.
- 예시: `read_file`은 read tool이고, `edit_file`이나 `send_email`은 write tool이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `17-2. read tool vs write tool`
- 맥락 / 왜 나왔는지: 모든 도구의 위험도가 같지 않기 때문에, approval policy와 least privilege를 설계할 때 이 구분이 핵심이 된다.

### 최소 권한 원칙

- 한국어: 최소 권한 원칙
- 영어: Least privilege
- 쉬운 정의: 꼭 필요한 만큼의 권한만 주자는 원칙이다.
- 실제 정의: 도구나 실행 환경에 필요한 최소 범위의 권한만 부여해, 실수나 공격이 나더라도 피해를 줄이려는 보안 원칙이다.
- 예시: 파일 읽기만 필요한 작업에는 수정 권한을 주지 않고, 특정 폴더만 수정 가능하게 제한하는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `17-5. least privilege 원칙`
- 맥락 / 왜 나왔는지: agent가 강한 도구를 쓸수록 사고 위험이 커지므로, 권한을 넓게 주는 대신 좁게 제한하는 설계가 필요해서 나온다.

### 외부 실행기

- 한국어: 외부 실행기
- 영어: External executor
- 쉬운 정의: 모델이 요청한 일을 실제로 바깥 세계에서 해 주는 주체다.
- 실제 정의: tool backend, local process, shell, browser, API client처럼 모델 바깥에서 실제 action을 수행하고 world state를 바꾸는 실행 계층이다.
- 예시: 모델이 `get_weather` 요청을 내면, 실제 날씨 API를 호출하는 코드가 external executor 역할을 한다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `6. 모델과 실행 주체는 다르다`, `8-4. Tool calling은 어떻게 발전했는가`
- 맥락 / 왜 나왔는지: "모델이 직접 실행한다"는 오해를 더 정확히 깨기 위해, 실제 action은 언제나 모델 밖에서 일어난다는 점을 강조하려고 나온다.

### 구조화된 출력

- 한국어: 구조화된 출력
- 영어: Structured output
- 쉬운 정의: 자유롭게 길게 쓰는 대신, 정해진 틀에 맞춰 답하게 하는 출력 방식이다.
- 실제 정의: JSON, tagged block, schema-constrained object처럼 파싱 가능한 형식으로 응답을 생성하게 하는 방식이다. tool calling과 output contract의 심화 개념으로 볼 수 있다.
- 예시: 자유서술 대신 `{"title":"...", "summary":"...", "risk":"..."}` 형태로 답하게 만드는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `13. Model output / parsing layer`, `15-1. 최소한 알아야 할 것`
- 맥락 / 왜 나왔는지: runtime이 모델 출력을 더 안정적으로 검증하고 다음 단계로 넘기기 위해, 자연어만이 아니라 구조화된 형태가 중요하다는 맥락에서 나온다.

### 구분자

- 한국어: 구분자
- 영어: Delimiter
- 쉬운 정의: 입력 안에서 어디부터 어디까지가 한 덩어리인지 나눠 주는 표시다.
- 실제 정의: XML 태그, markdown fence, special marker, section header처럼 문맥 블록의 경계를 명확히 하는 포맷 요소다.
- 예시: `<context>...</context>`, `````json ... ````` 같은 형태가 delimiter 역할을 한다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `5. 모델은 prompt를 실제로 어떻게 보는가`
- 맥락 / 왜 나왔는지: instruction, context, example, output contract를 섞어 넣을 때 경계가 흐려지면 모델이 잘못 읽기 쉬워서, formatting과 함께 중요하다고 설명된다.

### 제어 토큰

- 한국어: 제어 토큰
- 영어: Control token
- 쉬운 정의: 사람보다는 모델과 포맷터가 알아보는 특별한 표시라고 보면 된다.
- 실제 정의: role, turn, tool block, channel 같은 구조를 모델 입력 시퀀스 안에서 구분하기 위해 formatter가 넣는 special token 또는 marker다.
- 예시: chat template가 system/user/assistant 구간을 구분하는 특수 표시를 넣어 최종 token sequence를 만드는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`의 `1. API / 모델 레벨에서는 무엇이 일어나는가`
- 맥락 / 왜 나왔는지: 사람 눈에는 메시지 리스트처럼 보여도, 모델은 결국 직렬화된 토큰 시퀀스를 본다는 점을 이해시키기 위해 나온다.

### 정적 접두부 / 동적 접미부

- 한국어: 정적 접두부 / 동적 접미부
- 영어: Static prefix / Dynamic suffix
- 쉬운 정의: 거의 안 바뀌는 앞부분과 자주 바뀌는 뒷부분을 나눠 보는 관점이다.
- 실제 정의: system prompt, 긴 예시, tool definition처럼 안정적인 입력은 prefix에 두고, user query, retrieval result, timestamp처럼 요청마다 달라지는 정보는 suffix에 두는 prompt layout 전략이다.
- 예시: `system prompt + examples + tool schema`를 앞에 두고, 맨 뒤에 `이번 질문`만 붙이는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_03_prompt_templating.md`의 `6. Prompt templating과 prompt caching의 연결`, `chapter_04_prompt_caching.md`
- 맥락 / 왜 나왔는지: prompt caching의 hit rate를 높이고, prompt를 재사용 가능하게 설계하기 위해 중요한 구조 원칙으로 나온다.

### KV 캐시

- 한국어: KV 캐시
- 영어: KV cache
- 쉬운 정의: 모델이 방금 계산한 일부를 기억해 뒀다가, 같은 요청 안에서 다음 계산을 덜 하게 만드는 내부 캐시다.
- 실제 정의: attention 계산에서 만들어진 key/value를 저장해, 토큰을 하나씩 생성할 때 이전 attention 계산을 반복하지 않도록 하는 생성 중 최적화다.
- 예시: 긴 문장을 생성할 때 앞부분 attention을 매번 처음부터 다시 계산하지 않게 해 주는 내부 재사용 메커니즘이다.
- 나온 위치: `week3/chapter_notes/chapter_04_prompt_caching.md`의 `5. 기술적으로는 무엇이 캐시되는가`
- 맥락 / 왜 나왔는지: prompt caching과 자주 헷갈리지만, KV cache는 한 request 안의 재사용이고 prompt caching은 request 사이 prefix 재사용이라는 점을 구분하려고 나온다.

### Harmony

- 한국어: 하모니
- 영어: Harmony
- 쉬운 정의: 모델 출력이 어떤 구조로 직렬화될 수 있는지 보여 주는 예시 포맷이라고 보면 된다.
- 실제 정의: role, channel, special token, structured output format이 실제 모델 입력/출력 표현에서 어떻게 쓰일 수 있는지를 보여 주는 실예다. 다만 모든 agent 시스템의 보편 규격은 아니다.
- 예시: `assistant`의 일반 답변과 `tool call` 블록이 구분된 형식을 문서로 보여 주는 예시 포맷으로 이해하면 된다.
- 나온 위치: `week2/week2_notion_learning_note.md`의 `13-4. Harmony는 어떻게 봐야 하나`, `week3/chapter_notes/chapter_02_prompt_structure_and_types.md`
- 맥락 / 왜 나왔는지: tokenizer와 별개로, 모델 출력이 구조화된 직렬화 포맷을 가질 수 있다는 감각을 잡게 하려고 나온다.

### 연쇄 사고

- 한국어: 연쇄 사고
- 영어: Chain-of-Thought, CoT
- 쉬운 정의: 답만 바로 말하게 하지 않고, 중간 생각 단계를 드러내며 풀게 하는 방식이다.
- 실제 정의: few-shot exemplars나 reasoning trigger를 통해 intermediate reasoning step을 노출하게 만들어 arithmetic, commonsense, symbolic reasoning 성능을 높이려는 prompting 기법이다.
- 예시: 수학 문제에 대해 정답만 말하는 대신, `먼저 숫자를 정리하고, 다음에 계산하자`처럼 단계적으로 풀게 하는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `3. 2022: reasoning prompt가 본격화된 시기`
- 맥락 / 왜 나왔는지: prompting 연구가 단순 task adaptation에서 reasoning 보조로 확장된 대표 사례라서 중요하다.

### ReAct

- 한국어: 리액트
- 영어: ReAct
- 쉬운 정의: 생각만 하지 말고, 중간에 도구를 써서 확인하고 다시 생각하게 만드는 방식이다.
- 실제 정의: reasoning과 acting을 interleave하여, 모델이 검색이나 환경 상호작용으로 정보를 갱신하며 문제를 풀게 하는 agentic prompting 구조다.
- 예시: `생각 -> 검색 -> 검색 결과 읽기 -> 다시 생각 -> 답변` 흐름으로 진행하는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `4. 2023: prompting이 agentic prompting으로 이동`
- 맥락 / 왜 나왔는지: prompt 연구가 static QA accuracy를 넘어서 interaction success까지 보기 시작한 전환점이라서 등장한다.

### 자기 일관성

- 한국어: 자기 일관성
- 영어: Self-Consistency
- 쉬운 정의: 한 번만 생각하지 않고 여러 번 풀어 본 뒤, 가장 많이 겹치는 답을 고르는 방식이다.
- 실제 정의: CoT reasoning path를 여러 번 샘플링하고, 가장 일관된 답을 aggregation으로 선택하는 decoding 전략이다.
- 예시: 같은 문제를 세 번 풀게 해서 답이 `42, 42, 39`라면 `42`를 고르는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `3. 2022: reasoning prompt가 본격화된 시기`
- 맥락 / 왜 나왔는지: prompt 문장 자체보다 reasoning trace distribution과 aggregation이 성능에 영향을 준다는 점을 보여 주기 위해 나온다.

### 단계 분해

- 한국어: 단계 분해
- 영어: Least-to-Most
- 쉬운 정의: 어려운 문제를 바로 풀지 않고, 더 작은 쉬운 문제들로 쪼개서 차례대로 푸는 방식이다.
- 실제 정의: 복잡한 task를 subproblem sequence로 나눈 뒤 easy-to-hard 순서로 해결하게 하여 compositional generalization을 높이려는 prompting 전략이다.
- 예시: 긴 수학 문제를 `조건 파악 -> 식 세우기 -> 계산`처럼 더 작은 단계로 나눠 푸는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `3. 2022: reasoning prompt가 본격화된 시기`
- 맥락 / 왜 나왔는지: prompting이 단순 설명 문구를 넘어서 decomposition strategy가 될 수 있음을 보여 주는 대표 사례다.

### 계획 후 해결

- 한국어: 계획 후 해결
- 영어: Plan-and-Solve
- 쉬운 정의: 바로 답하지 않고, 먼저 할 일을 계획한 뒤 그 계획대로 푸는 방식이다.
- 실제 정의: zero-shot CoT의 missing-step 문제를 줄이기 위해 reasoning을 `plan -> solve` 두 단계로 나누는 prompting 구조다.
- 예시: `1. 먼저 어떤 정보를 쓸지 계획 세우기 2. 그다음 계산하기`처럼 순서를 명시하는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `4. 2023: prompting이 agentic prompting으로 이동`
- 맥락 / 왜 나왔는지: reasoning을 더 길게 쓰는 것과, reasoning 절차를 구조화하는 것은 다르다는 점을 보여 주기 위해 나온다.

### 생각의 나무

- 한국어: 생각의 나무
- 영어: Tree of Thoughts
- 쉬운 정의: 한 줄로만 생각하지 않고, 여러 생각 길을 펼쳐 보고 더 나은 길을 고르는 방식이다.
- 실제 정의: 단일 left-to-right chain 대신 여러 thought path를 탐색하고, self-evaluation과 backtracking까지 허용하는 search-based reasoning framing이다.
- 예시: 퍼즐을 풀 때 답 하나만 밀어붙이지 않고, 가능한 풀이 3개를 잠깐씩 시도해 보고 가장 유망한 길을 이어 가는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `4. 2023: prompting이 agentic prompting으로 이동`
- 맥락 / 왜 나왔는지: prompting이 점점 planner/search controller처럼 확장되는 흐름을 보여 주는 기법이라서 나온다.

### 자기 수정

- 한국어: 자기 수정
- 영어: Self-Refine
- 쉬운 정의: 초안을 한 번 쓰고 끝내지 않고, 스스로 피드백한 뒤 다시 고치는 방식이다.
- 실제 정의: 같은 모델이 draft 생성, self-feedback, revision을 반복하면서 iterative refinement를 수행하는 prompting 루프다.
- 예시: `초안 작성 -> 문제점 3개 지적 -> 수정본 작성`처럼 같은 모델이 자기 결과를 다시 고치는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `4. 2023: prompting이 agentic prompting으로 이동`
- 맥락 / 왜 나왔는지: 좋은 prompt의 기준이 단일 답변 품질에서 반복 수정 후 개선되는가로 넓어진 사례다.

### 언어적 반성

- 한국어: 언어적 반성
- 영어: Reflexion
- 쉬운 정의: 이전에 실패한 경험을 말로 정리해 두고, 다음 시도에 반영하는 방식이다.
- 실제 정의: verbal reinforcement와 episodic memory를 활용해 실패 경험을 누적하고, 다음 trial에서 더 나은 행동 정책처럼 활용하는 self-improvement 흐름이다.
- 예시: `지난번에는 검색 순서를 잘못 골랐다`는 메모를 남기고 다음 시도에서는 먼저 검색부터 하게 만드는 식이다.
- 나온 위치: `week3/chapter_notes/chapter_05_prompting_history.md`의 `4. 2023: prompting이 agentic prompting으로 이동`
- 맥락 / 왜 나왔는지: prompt가 단발성 입력이 아니라, 여러 시도 사이에 누적되는 policy-like artifact가 될 수 있음을 보여 준다.

### 감독 미세조정

- 한국어: 감독 미세조정
- 영어: Supervised Fine-Tuning, SFT
- 쉬운 정의: 사람이 써 준 좋은 예시를 많이 보여 주며, 그 스타일대로 답하도록 모델을 다시 학습시키는 단계다.
- 실제 정의: labeled demonstration이나 instruction-following 데이터로 모델을 추가 학습시켜, 전반적인 응답 스타일과 task 수행 방식을 맞추는 training-time 정렬 방법이다.
- 예시: 고객지원 답변 예시 수만 개로 모델을 다시 학습시켜, 항상 같은 형식과 톤으로 답하게 만드는 식이다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `11. Prompting의 한계와 학습 레이어`
- 맥락 / 왜 나왔는지: prompting만으로는 일관된 스타일, 전역 행동, 장기적 선호 정렬을 완전히 통제하기 어렵기 때문에 등장한다.

### 인간 피드백 기반 강화학습

- 한국어: 인간 피드백 기반 강화학습
- 영어: Reinforcement Learning from Human Feedback, RLHF
- 쉬운 정의: 사람이 두 답을 비교해 어떤 답이 더 좋은지 알려 주고, 그 선호를 반영해 모델을 더 맞추는 방식이다.
- 실제 정의: human preference ranking으로 reward model을 만들고, 그 reward를 기준으로 policy를 업데이트하는 training-time 정렬 파이프라인이다.
- 예시: 사람이 `답변 A가 더 친절하다`고 반복해서 표시하면, 모델이 그런 스타일을 더 자주 내도록 조정하는 식이다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `11. Prompting의 한계와 학습 레이어`
- 맥락 / 왜 나왔는지: 단순 instruction-following을 넘어서, 선호와 안전 기준까지 전역적으로 맞추기 위해 나온다.

### 직접 선호 최적화

- 한국어: 직접 선호 최적화
- 영어: Direct Preference Optimization, DPO
- 쉬운 정의: 사람이 더 좋아한 답 쪽으로 모델을 바로 끌어당기도록 단순화한 선호 학습 방식이다.
- 실제 정의: reward model과 RLHF 파이프라인을 더 단순하게 바꿔, preference pair를 바탕으로 직접 모델을 최적화하는 training-time 정렬 방법이다.
- 예시: `A가 B보다 낫다`는 선호 데이터만으로, 별도 복잡한 RL 단계 없이 A 같은 답을 더 내게 만드는 식이다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `11. Prompting의 한계와 학습 레이어`
- 맥락 / 왜 나왔는지: RLHF의 복잡한 파이프라인을 단순화하면서도 선호 정렬 효과를 얻으려는 흐름에서 등장한다.

### 헌법 기반 정렬

- 한국어: 헌법 기반 정렬
- 영어: Constitutional AI
- 쉬운 정의: 사람 취향만 보는 대신, 미리 정한 원칙과 규칙을 기준으로 모델 행동을 맞추는 방식이다.
- 실제 정의: 인간 선호 외에 rule/principle과 AI feedback을 활용해 모델을 정렬하는 접근이다. prompting이 아니라 training-time 정렬에 가깝다.
- 예시: `위험한 요청은 거절하라`, `편견을 줄여라` 같은 원칙 묶음을 기준으로 모델 출력을 더 안전하게 조정하는 식이다.
- 나온 위치: `week3/week3_notion_study_note.md`의 `11. Prompting의 한계와 학습 레이어`
- 맥락 / 왜 나왔는지: 단순한 prompt 규칙만으로는 장기적 안전성과 거절 정책을 안정적으로 만들기 어렵기 때문에 등장한다.

## 묶어서 읽으면 좋은 항목

- `읽기 도구 / 쓰기 도구` + `최소 권한 원칙`
- `정적 접두부 / 동적 접미부` + `KV 캐시` + `프롬프트 캐싱`
- `CoT` + `Self-Consistency` + `Least-to-Most` + `Plan-and-Solve`
- `Self-Refine` + `Reflexion`
- `SFT` + `RLHF` + `DPO` + `Constitutional AI`

## 출처

- [week2_notion_learning_note.md](../week2/week2_notion_learning_note.md)
- [week3_notion_study_note.md](../week3/week3_notion_study_note.md)
- [chapter_02_prompt_structure_and_types.md](../week3/chapter_notes/chapter_02_prompt_structure_and_types.md)
- [chapter_04_prompt_caching.md](../week3/chapter_notes/chapter_04_prompt_caching.md)
- [chapter_05_prompting_history.md](../week3/chapter_notes/chapter_05_prompting_history.md)
