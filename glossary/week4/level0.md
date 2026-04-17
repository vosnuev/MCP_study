# Week 4 Glossary: Level 0

> 상태: 작성 완료
> 범위: Week 4를 처음 읽을 때 바로 부딪히는 가장 기본 용어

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
| 검색 / 검색 회수 | Retrieval | Week 4 전체의 출발점 |
| 검색 증강 생성 | RAG | 가장 핵심 구조 용어 |
| 청킹 | Chunking | 문서를 나누는 기본 작업 |
| 임베딩 | Embedding | 의미 기반 검색을 이해하기 위해 필요 |
| 인덱스 | Index | 왜 빨리 찾을 수 있는지 이해하기 위해 필요 |
| 벡터 데이터베이스 | Vector database | RAG에서 자주 나오는 저장소 |
| 그래프 데이터베이스 | Graph database | GraphRAG를 보기 전에 필요 |
| 메모리 | Memory | retrieval과 다른 축을 이해하기 위해 필요 |

## 상세

### 검색 / 검색 회수

- 한국어: 검색 / 검색 회수
- 영어: Retrieval
- 쉬운 정의: 필요한 정보를 다시 찾아 가져오는 것이다.
- 실제 정의: 외부 문서, 데이터베이스, 그래프, 히스토리에서 현재 질문에 맞는 정보를 선택해 context로 다시 넣는 과정이다.
- 예시: 질문에 답하기 전에 관련 문단 몇 개를 먼저 찾아오는 것이다.
- 나온 위치: `week4/week4_rag_memory_weekly_overview_notion.md`
- 맥락 / 왜 나왔는지: Week 4는 왜 retrieval이 필요해졌는가에서 시작한다.

### 검색 증강 생성

- 한국어: 검색 증강 생성
- 영어: Retrieval-Augmented Generation, RAG
- 쉬운 정의: 모델이 아는 것만 쓰지 않고, 바깥 자료를 찾아 보고 답하는 방식이다.
- 실제 정의: 검색된 외부 지식을 현재 프롬프트에 넣어 생성 품질과 근거성을 높이는 구조다.
- 예시: 내부 문서를 먼저 검색한 뒤, 그 문서 내용을 참고해서 답하는 챗봇이다.
- 나온 위치: `week4/week4_rag_memory_weekly_overview_notion.md`
- 맥락 / 왜 나왔는지: Week 4에서 retrieval을 가장 대표적으로 설명하는 기본 구조이기 때문이다.

### 청킹

- 한국어: 청킹
- 영어: Chunking
- 쉬운 정의: 긴 문서를 작은 조각으로 나누는 일이다.
- 실제 정의: 검색과 임베딩을 하기 쉽게 문서를 일정 크기와 경계 기준으로 분할하는 전처리 단계다.
- 예시: 보고서 100페이지를 문단 단위 조각으로 나누는 것이다.
- 나온 위치: `week4/chapter_notes/week4_ch02_vanilla_rag_baseline.md`
- 맥락 / 왜 나왔는지: 문서를 어떻게 자르느냐가 retrieval 품질에 바로 영향을 주기 때문이다.

### 임베딩

- 한국어: 임베딩
- 영어: Embedding
- 쉬운 정의: 문장을 숫자 벡터로 바꿔서 비슷한 의미끼리 가깝게 놓는 표현이다.
- 실제 정의: 텍스트를 dense vector로 변환해 semantic similarity 검색이 가능하게 하는 표현 방식이다.
- 예시: "환불 규정"과 "리턴 정책" 같은 말이 의미가 비슷하면 가까운 벡터로 놓일 수 있다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: keyword match를 넘어 의미 기반 검색을 설명할 때 필수다.

### 인덱스

- 한국어: 인덱스
- 영어: Index
- 쉬운 정의: 데이터를 더 빨리 찾게 도와주는 정리표다.
- 실제 정의: 전체 데이터를 매번 처음부터 훑지 않도록 검색 경로를 미리 정리해 둔 자료구조다.
- 예시: 책 뒤쪽 찾아보기처럼, 원하는 내용을 빨리 찾게 도와주는 구조다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: retrieval은 "무엇을 찾는가"뿐 아니라 "어떻게 빠르게 찾는가"도 중요하기 때문이다.

### 벡터 데이터베이스

- 한국어: 벡터 데이터베이스
- 영어: Vector database
- 쉬운 정의: 벡터로 바뀐 문서를 저장하고 비슷한 것끼리 찾는 데 특화된 저장소다.
- 실제 정의: embedding vector를 저장하고 nearest-neighbor search를 빠르게 수행하도록 최적화된 데이터 시스템이다.
- 예시: 질문 임베딩과 가까운 문서 임베딩 몇 개를 바로 찾는 식이다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: RAG를 구현할 때 가장 자주 함께 등장하는 저장소 유형이기 때문이다.

### 그래프 데이터베이스

- 한국어: 그래프 데이터베이스
- 영어: Graph database
- 쉬운 정의: 점과 선처럼 관계를 중심으로 저장하는 데이터베이스다.
- 실제 정의: entity와 relation을 node / edge 구조로 저장하고 traversal에 강한 DB다.
- 예시: 사람, 회사, 프로젝트 사이 연결을 따라가며 질의하는 경우다.
- 나온 위치: `week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md`
- 맥락 / 왜 나왔는지: GraphRAG와 relation-heavy retrieval을 설명하려면 먼저 graph DB 감각이 필요하다.

### 메모리

- 한국어: 메모리
- 영어: Memory
- 쉬운 정의: 예전 정보나 상태를 다시 꺼내 현재 대화에 넣는 장치다.
- 실제 정의: 과거 상호작용, 선호, 상태를 저장했다가 필요할 때 context로 재주입하는 레이어다.
- 예시: 사용자가 예전에 좋아한다고 한 스타일을 다음 답변에 반영하는 경우다.
- 나온 위치: `week4/week4_rag_memory_weekly_overview_notion.md`
- 맥락 / 왜 나왔는지: Week 4는 RAG뿐 아니라 memory를 함께 context engineering 관점으로 다룬다.

## 출처

- [week4_rag_memory_weekly_overview_notion.md](../../week4/week4_rag_memory_weekly_overview_notion.md)
- [prerequisite_database_and_embedding_basics_for_rag.md](../../week4/chapter_notes/prerequisite_database_and_embedding_basics_for_rag.md)
