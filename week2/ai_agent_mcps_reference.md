# Week 2 - AI 에이전트 MCPs 레퍼런스

## 0. 정리 기준

- 출처: 크롬의 `AI 에이전트 MCPs` 관련 탭 묶음에서 확인한 링크
- 목적: `week2_notion_learning_note.md`에 후속 반영할 영상/보조 자료를 먼저 별도 정리
- 제외: YouTube 검색 결과 탭은 실제 참고 자료가 아니므로 제외
- 메모: `Tokenizer`는 나중에 `Harmony / next-token prediction / output parsing` 파트와 묶어 설명하기 좋음

---

## 1. MCP 직접 관련 영상

| 제목 | 채널 | 무엇을 다루는가 | 수업에서 쓰는 포인트 | 링크 |
|---|---|---|---|---|
| The Model Context Protocol (MCP) | Anthropic | MCP가 왜 필요한지, 외부 데이터/도구와 AI 앱을 어떻게 연결하는지 표준 관점에서 설명 | 수업 오프닝에서 "MCP는 툴 하나가 아니라 연결 규약"이라는 감각을 잡기 좋음 | [영상](https://www.youtube.com/watch?v=CQywdSdi5iA) |
| Why Everyone’s Talking About MCP? | ByteByteGo | MCP가 갑자기 중요해진 이유를 시스템 관점에서 짧고 명확하게 풀어줌 | 깊은 스펙 전에 큰 그림을 잡는 용도로 적합 | [영상](https://www.youtube.com/watch?v=_d0duu3dED4) |
| Claude's Model Context Protocol is here... Let's test it | Fireship | TypeScript로 MCP 서버를 직접 만들어 보면서 동작 흐름을 빠르게 보여줌 | "모델이 직접 실행하는 게 아니라 런타임이 연결한다"는 감각을 데모형으로 보여주기 좋음 | [영상](https://www.youtube.com/watch?v=HyzlYwjoXOQ) |
| Docker Just Made Using MCP Servers 100x Easier (One Click Installs!) | Cole Medin | MCP 서버 탐색/설치의 번거로움과 Docker 기반 배포/설치 흐름을 설명 | 로컬 MCP 서버 실습 전에 운영 관점의 현실적인 문제를 짚기 좋음 | [영상](https://www.youtube.com/watch?v=TxlVdB2gmGE) |
| Remote MCPs: What we learned from shipping | AI Engineer | Remote MCP 지원을 실제로 배포하면서 겪은 아키텍처 선택, 인증, transport 이슈를 공유 | "local MCP" 이후 "remote MCP"로 확장될 때 무엇이 복잡해지는지 연결하기 좋음 | [영상](https://www.youtube.com/watch?v=0NHCyq8bBcM) |
| Intro to OAuth for MCP Servers | MCP Developers Summit | MCP 서버 보안을 위한 OAuth 2.0 기초와 권한 위임 흐름을 실무적으로 소개 | `authorization`, `delegated access`, `remote server auth` 프리뷰용으로 좋음 | [영상](https://www.youtube.com/watch?v=mYKMwZcGynw) |
| Why is MCP Auth Hard and What Are We Planning to Do About It | MCP Developers Summit | 범용 클라이언트-서버 연결과 전통적인 OAuth 패턴이 충돌하는 지점을 설명 | 왜 MCP auth가 단순한 "로그인 붙이기" 문제가 아닌지 토론하기 좋음 | [영상](https://www.youtube.com/watch?v=wvtGlur2SdI) |

---

## 2. Skill / Tool Use / Coding Agent 관점

| 제목 | 채널 | 무엇을 다루는가 | 수업에서 쓰는 포인트 | 링크 |
|---|---|---|---|---|
| Don't Build Agents, Build Skills Instead | AI Engineer | 에이전트보다 `skill`을 절차적 지식의 패키지로 보는 관점을 제안 | `tool`과 `skill`을 같은 층위로 보면 안 된다는 설명에 직접 연결 가능 | [영상](https://www.youtube.com/watch?v=CEvIs9y1uog) |
| Tips for building AI agents | Anthropic | 에이전트를 만들 때 흔히 겪는 함정, 실행 루프 설계, 실패 패턴을 조언 | 추상 개념보다 "실제로 만들면 어디서 무너지는가"를 보완하기 좋음 | [영상](https://www.youtube.com/watch?v=LP5OCa20Zpg) |
| Building Claude Code with Boris Cherny | The Pragmatic Engineer | Claude Code가 어떻게 설계되었는지, 코딩 에이전트 제품화에서 무엇이 중요한지 다룸 | host runtime, tool orchestration, product layer를 현실 시스템 관점으로 보여주기 좋음 | [영상](https://www.youtube.com/watch?v=julbw1JuAz0) |
| How does OpenAI Function Calling work? | Learn Data with Mark | function calling의 내부 구조와 간단한 API 호출 예제를 설명 | `tool calling = 실행 요청 표현`, `실행은 런타임`이라는 구분을 설명하기 좋음 | [영상](https://www.youtube.com/watch?v=Qor2VZoBib0) |
| How I Made Claude Code WAY Better With Vercel Agent Skills | Better Stack | Vercel Agent Skills 생태계를 통해 coding agent를 확장하는 흐름을 다룸 | skill-like abstraction이 왜 다시 주목받는지 최근 사례로 쓰기 좋음 | [영상](https://www.youtube.com/watch?v=PkeC2hNQ9Zw) |
| Skills Had ONE Job (They Failed) | Better Stack | skills와 `agents.md`류 문서 기반 컨텍스트 제공 방식을 비교하며 한계를 짚음 | skill을 만능 해법처럼 보지 않고, instruction bundle의 trade-off를 설명할 때 유용 | [영상](https://www.youtube.com/watch?v=i0W90tlKfYg) |

---

## 3. AI Agent 구조 감각용 영상

| 제목 | 채널 | 무엇을 다루는가 | 수업에서 쓰는 포인트 | 링크 |
|---|---|---|---|---|
| 5 Types of AI Agents: Autonomous Functions & Real-World Applications | IBM Technology | AI agent 유형을 단계적으로 소개하고 실제 활용 예시를 붙여 설명 | 초반에 "에이전트"라는 말이 너무 넓게 쓰인다는 점을 정리하기 좋음 | [영상](https://www.youtube.com/watch?v=fXizBc03D7E) |
| What Are AI Agents Really About? | ByteByteGo | AI agent라는 개념이 실제로 무엇을 뜻하는지 구조적으로 설명 | 수업 초반의 개념 정리용 보조 자료로 적합 | [영상](https://www.youtube.com/watch?v=eHEHE2fpnWQ) |
| AI agent design patterns | Google Cloud Tech | agentic pattern과 multi-agent pattern을 코드/설계 관점에서 소개 | 단일 tool loop 이후 orchestration pattern으로 확장할 때 연결하기 좋음 | [영상](https://www.youtube.com/watch?v=GDm_uH6VxPY) |
| Everything You Thought About Building AI Agents is Wrong | Cole Medin | 기존 agent framework 중심 접근이 어떻게 바뀌고 있는지, coding agent/skills 흐름을 중심으로 재해석 | "최근 에이전트 빌딩의 무게중심"을 이야기할 때 참고하기 좋음 | [영상](https://www.youtube.com/watch?v=gmaHRwijOXs) |
| Don't learn AI Agents without Learning these Fundamentals | KodeKloud | LLM, token, embedding, tool use 등 기초를 넓게 훑으며 agent 입문을 구조화함 | 학습자 보충 자료로 적합하고, 빠진 기초 개념을 보강하는 데 유용 | [영상](https://www.youtube.com/watch?v=ZaPbP9DwBOE) |
| Multi Agent Systems Explained: How AI Agents & LLMs Work Together | IBM Technology | 여러 agent가 협업하는 multi-agent 구조를 소개 | 이번 주 핵심은 아니지만 후속 확장 주제로 자연스럽게 연결 가능 | [영상](https://www.youtube.com/watch?v=sWH0T4Zez6I) |

---

## 4. 실습 보조 자료

| 자료 | 종류 | 무엇을 보는가 | 수업에서 쓰는 포인트 | 링크 |
|---|---|---|---|---|
| OpenAI Tokenizer | 인터랙티브 도구 | 텍스트가 실제로 어떤 토큰으로 쪼개지는지 확인 | `LLM = next-token prediction` 설명, prompt 길이 감각, Harmony/serialization 파트와 연결하기 좋음 | [도구](https://platform.openai.com/tokenizer) |

---

## 5. 추천 시청 순서

1. `The Model Context Protocol (MCP)` -> `Why Everyone’s Talking About MCP?` -> `Claude's Model Context Protocol is here... Let's test it`
2. `Intro to OAuth for MCP Servers` -> `Why is MCP Auth Hard...` -> `Remote MCPs: What we learned from shipping`
3. `How does OpenAI Function Calling work?` -> `Don't Build Agents, Build Skills Instead` -> `Building Claude Code with Boris Cherny`
4. `Tips for building AI agents` -> `AI agent design patterns` -> `Multi Agent Systems Explained`

---

## 6. 다음 편집 단계에서 바로 반영할 후보

- `week2_notion_learning_note.md`의 `22. 참고 링크 모음` 중 영상 자료 섹션을 이 문서 기준으로 재정리
- MCP auth / remote MCP / skills 논의는 현재 노트의 `15. MCP low-level picture`, `16. Skill을 middle layer로 보기`, `17. Security / trust boundary / approval` 파트에 보강 가능
- `Tokenizer`는 현재 노트의 `13. Model output / parsing layer`에 연결해서 `tokenizer != output format` 설명 바로 아래에 넣기 좋음
- `skills` 관련 자료는 서로 주장 방향이 다르므로, 하나의 정답처럼 합치기보다 `찬성 관점`과 `비판 관점`을 같이 두는 편이 좋음

---

## 7. 제외한 탭

- YouTube 검색 결과 탭 3개는 실제 참고 링크가 아니라 검색 상태라서 제외
- `week2` 노트 편집 단계에서는 위 표의 실제 영상/도구 링크만 반영하는 편이 깔끔함
