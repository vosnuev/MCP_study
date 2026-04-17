# Week 2 Glossary: Level 2

> 상태: 작성 완료
> 범위: Week 2를 다 본 뒤 구조와 운영을 더 정확히 이해하기 위한 심화 용어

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
| 네임스페이스 | Namespace | 많은 도구를 정리하는 운영 방식 |
| 지연 로딩 | Deferred loading | 도구가 많아질 때 필요한 전략 |
| 읽기 도구 / 쓰기 도구 | Read tool / Write tool | 위험도 구분에 중요 |
| 최소 권한 원칙 | Least privilege | 보안 설계 핵심 원칙 |
| 외부 실행기 | External executor | 실제 world state를 바꾸는 주체를 분리하기 위해 필요 |
| 샌드박스 | Sandbox | 강한 도구를 안전하게 쓰기 위해 필요 |

## 상세

### 네임스페이스

- 한국어: 네임스페이스
- 영어: Namespace
- 쉬운 정의: 비슷한 도구를 폴더처럼 묶는 방식이다.
- 실제 정의: 기능적으로 가까운 tool들을 같은 범주 이름 아래 묶어 찾기 쉽고 헷갈리지 않게 만드는 구조다.
- 예시: `filesystem.read`, `filesystem.write`, `web.search`처럼 나누는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: 도구가 많아질수록 이름이 비슷해져 잘못 고르는 문제가 생기기 때문이다.

### 지연 로딩

- 한국어: 지연 로딩
- 영어: Deferred loading
- 쉬운 정의: 처음부터 전부 보여 주지 않고, 필요할 때만 나중에 불러오는 방식이다.
- 실제 정의: 모든 tool definition을 초기 context에 넣지 않고 현재 요청과 관련된 것만 동적으로 로드하는 전략이다.
- 예시: 처음에는 `tool_search`만 주고, 이후 필요한 도구 설명을 추가로 넣는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: context 길이와 도구 선택 복잡도를 함께 줄이기 위한 운영 기법이다.

### 읽기 도구 / 쓰기 도구

- 한국어: 읽기 도구 / 쓰기 도구
- 영어: Read tool / Write tool
- 쉬운 정의: 읽기 도구는 정보만 가져오고, 쓰기 도구는 실제 상태를 바꾼다.
- 실제 정의: read tool은 조회와 검색이 목적이고, write tool은 파일 수정, 메일 발송, 셸 실행처럼 world state를 바꾼다.
- 예시: `read_file`은 read tool이고 `edit_file`은 write tool이다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: 모든 도구의 위험도가 같지 않기 때문에 승인 정책을 나눌 때 핵심 기준이 된다.

### 최소 권한 원칙

- 한국어: 최소 권한 원칙
- 영어: Least privilege
- 쉬운 정의: 꼭 필요한 만큼만 권한을 주자는 원칙이다.
- 실제 정의: 도구와 실행 환경에 최소 범위의 권한만 부여해서 사고나 공격이 나도 피해를 줄이려는 보안 원칙이다.
- 예시: 읽기만 필요한 작업에는 수정 권한을 주지 않는 식이다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: 강한 도구를 넓게 열어 두면 agent의 실수도 크게 번질 수 있기 때문이다.

### 외부 실행기

- 한국어: 외부 실행기
- 영어: External executor
- 쉬운 정의: 모델이 요청한 일을 진짜로 바깥에서 해 주는 주체다.
- 실제 정의: shell, browser, API client, tool backend처럼 모델 밖에서 action을 수행하는 실행 계층이다.
- 예시: 날씨 API를 실제로 호출하는 코드가 외부 실행기다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: 모델이 직접 세상을 바꾸는 것이 아니라는 점을 더 분명하게 보여 주기 위해 나온다.

### 샌드박스

- 한국어: 샌드박스
- 영어: Sandbox
- 쉬운 정의: 위험한 도구를 제한된 놀이터 안에서만 돌리게 하는 장치다.
- 실제 정의: 파일 접근, 네트워크, 실행 권한을 제한해서 강한 도구를 격리 실행하는 환경이다.
- 예시: 특정 폴더만 읽게 하거나 인터넷 접근을 막는 실행 환경을 생각하면 된다.
- 나온 위치: `week2/week2_notion_learning_note.md`
- 맥락 / 왜 나왔는지: approval policy와 함께 실제 안전장치를 설명할 때 꼭 같이 나오는 개념이다.

## 출처

- [week2_notion_learning_note.md](../../week2/week2_notion_learning_note.md)
