# Week 5 Slide Blueprint

> 상태: 구형 framing 초안
> 최신 기준 문서: [week5_tool_using_agents_research_summary.md](./week5_tool_using_agents_research_summary.md)

## 주제

**Context Engineering for Tool-Using Coding Agents**

부제:

**Tool Schema / Runtime Loop / MCP Client-Server / Coding Agent 연결**

## 이번 덱의 권장 구조

### Part 1. Recap -> Runtime Internals -> Frameworks

1. Week 2 recap: LLM은 실행하지 않는다
2. prompting에서 context engineering으로 확장
3. tool schema는 contract다
4. tool calling runtime loop
5. Python framework 비교
6. 실제 OSS framework 코드 해부 포인트

### Part 2. MCP Deep Dive

7. MCP는 어디에 꽂히는가
8. host / client / server 구분
9. initialize / capability negotiation
10. tools/list / tools/call / resources / prompts
11. stdio와 remote transport

### Part 3. Coding Agent CLI Case Studies

12. coding agent는 어떤 context bundle을 모델에게 넘기는가
13. config / instructions / permission / sandbox
14. built-in tool + MCP tool merge
15. Codex / Claude Code / OpenCode / Goose / Cline 비교
16. 실제 OSS coding agent 읽기 포인트

### Practical. Lab + Homework

17. framework 없이 tool runtime 직접 구현하는 lab
18. Python stdio MCP server 과제 소개
19. resource + tool 필수 요구사항
20. coding agent에 붙여서 discovery / invocation demo 제출

## 발표 설계 포인트

- framework를 보기 전에 일반 lifecycle을 먼저 고정합니다.
- MCP는 tool calling loop의 “대체재”가 아니라 외부 capability 연결 계층으로 설명합니다.
- coding agent CLI 비교는 제품 나열이 아니라 `config / permission / runtime / MCP registration` 비교로 가져갑니다.
- 마지막 실습은 “이제 직접 만들어본다”로 닫아야 자연스럽습니다.

## 이번 주 한 줄 takeaway

**Week 2가 구조 이해였다면, Week 5는 그 구조가 실제 framework / MCP / coding agent 안에서 어떻게 구현되는지 확인하는 회차다.**
