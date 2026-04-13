# Appendix A. 현실 데이터: 문서 포맷과 Parsing

## 한 줄 핵심

실무 RAG의 절반은 retriever가 아니라, **문서가 처음부터 AI가 읽기 좋은 구조인가**에 달려 있다.

## 0. 왜 appendix로 두는가

- 이 주제는 retrieval 논문 자체보다 ingestion과 ops에 가깝다.
- 하지만 현업에서는 오히려 가장 자주 부딪히는 병목이라 appendix라도 반드시 들어가야 한다.

## 1. 핵심 메시지

- HWP, PDF, 표 중심 문서, 불명확한 제목 구조는 parsing 단계부터 retrieval 품질을 망칠 수 있다.
- AI-friendly document format은 “보기 예쁘게 정리된 문서”가 아니라, chunking과 metadata extraction이 쉬운 문서다.
- Markdown, JSON, CSV, 명확한 heading과 version metadata는 retrieval 이전 단계의 인프라다.

## 2. 핵심 source

### Source A. 국가AI전략위 문서 체계 혁신 발표

- 링크: [aikorea.go.kr 문서](https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363)
- source type: policy / public statement
- 기존 한글 문서 체계가 AI 활용에 비효율적이며, Markdown 같은 AI-friendly 포맷이 중요하다는 문제의식을 보여준다.
- 읽을 때 붙잡을 문장:
  - “retrieval 이전에 문서 구조가 이미 품질을 결정한다.”

### Source B. 실무 문서 사례 / 내부 문서 예시

- source type: practitioner experience
- 표, 이미지, 제목 구조 붕괴, 버전 정보 누락, 소유자 부재 같은 문제가 어떻게 chunk quality를 망치는지 보여주는 보조 자료로 쓴다.

## 3. 구조 설명

좋은 문서 포맷이 retrieval에 주는 이점은 아래와 같다.

- heading 기준 chunking이 가능하다.
- section metadata를 붙이기 쉽다.
- version, owner, source, date를 명확히 남길 수 있다.
- chunk boundary가 의미 단위와 더 잘 맞는다.

나쁜 문서 포맷은 반대로 아래 문제를 만든다.

- 제목/본문 경계 불명확
- 표와 문단 혼재
- OCR/파싱 오류
- 버전과 최신본 식별 실패

## 4. 읽고 나서 정리할 문장

- 좋은 retriever를 붙이기 전에, 먼저 좋은 문서를 만들어야 한다.
- 문서가 엉망이면 chunking부터 무너지고, 그러면 임베딩도 retrieval도 다 흔들린다.
- AI-friendly 문서는 예쁜 문서가 아니라, 구조가 명시된 문서다.

## 5. 생각해볼 예시

- 같은 내용을 `지저분한 원문`과 `잘 정리된 markdown 문서`로 나란히 놓고 비교해 보면 차이가 바로 보인다.
- chunk before/after를 비교하고, metadata 유무가 retrieval control에 어떤 차이를 주는지 직접 살펴보면 좋다.
- Lab 5 데모와 함께 보면 왜 문서 구조가 retrieval 이전 단계의 핵심인지 더 잘 이해된다.

## 6. 꼭 기억할 한 줄

> retrieval 이전 단계의 문서 구조가 이미 품질을 절반 이상 결정한다.

## 7. 참고 링크

- 국가AI전략위 문서 체계 혁신 발표: [https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363](https://aikorea.go.kr/web/board/brdDetail.do?menu_cd=000012&num=363)
