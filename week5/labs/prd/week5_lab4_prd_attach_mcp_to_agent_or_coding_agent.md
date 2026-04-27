# Lab 4 PRD
## 만든 MCP Server를 실제 Agent 또는 Coding Agent에 붙여보기

---

## 1. 목적
이번 랩의 목적은 **Lab 3에서 만든 MCP server를 실제 소비자(client)에게 연결해보는 것**이다.

참가자가 이 랩을 끝내면 아래를 이해해야 한다.

- MCP client는 framework/product 안에서 어느 레이어에 있는가
- MCP server가 제공한 tool/resource/prompt가 어떤 방식으로 노출되는가
- built-in tools와 MCP tools가 함께 보일 수 있다는 점
- config / permissions / approvals가 왜 중요해지는지

---

## 2. 이번 랩의 선택지
이 랩은 두 경로 중 하나를 택해도 된다.

### 경로 A. Framework attach
예시:
- PydanticAI
- LangChain
- OpenAI Agents SDK

### 경로 B. Product attach
예시:
- Codex CLI
- Claude Code
- OpenCode
- Cline
- goose
- Gemini CLI

수업에서는 **framework attach 1개 + product attach 1개** 정도만 보여줘도 충분하다.
이번 랩 노트북은 Lab 1과 연결하기 위해 framework attach는 LangChain MCP adapter를 사용하고, product attach는 Codex CLI config surface를 예시로 둔다.

---

## 3. 추천 데모 조합
### 추천 1
- Python MCP server (Lab 3 산출물)
- LangChain `MultiServerMCPClient` 또는 PydanticAI client로 attach
- 가장 구조가 선명함

### 추천 2
- 같은 MCP server
- Codex CLI 또는 Claude Code 또는 OpenCode 문서 흐름으로 config attach 설명
- framework와 product의 차이를 보여주기 좋음

---

## 4. 이번 랩에서 보여줄 것
### Framework attach일 때
- client/server object 생성
- toolset / adapter / mcp_servers 필드 등록
- agent run 시 tool discovery 또는 tool usage 확인
- result가 다시 agent output으로 이어지는 것 확인

### Product attach일 때
- 설정 파일 또는 CLI command로 MCP server 등록
- 서버 enable/disable
- tool discovery 확인
- 사용자 prompt를 넣었을 때 product가 MCP tool을 쓰는 장면 확인
- approval / permission prompt가 뜨는지 관찰

---

## 5. 핵심 학습 포인트
- MCP는 server만 만들면 끝나는 것이 아니다
- 실제 소비자 쪽에 client/adapter/config layer가 필요하다
- framework attach와 product attach는 UX가 다르다
- same protocol, different integration surface 라는 점이 드러난다

---

## 6. 랩 구조
### Step 1. attach 대상 선택
- PydanticAI 또는 LangChain 같은 framework
- Codex/Claude/OpenCode/Cline 같은 product

### Step 2. client 설정
- stdio command 또는 HTTP URL 등록
- 필요한 env/header/token 설정

### Step 3. tool discovery 확인
- agent/product가 tool list를 인식하는지 본다

### Step 4. 실제 질의
- MCP tool이 필요하도록 자연어 질문 입력

### Step 5. 실행 결과 관찰
- tool 호출 로그
- approval prompt
- final answer 확인

### Step 6. 비교 정리
- framework attach vs product attach 차이
- config / permissions / UX 차이

---

## 7. 성공 기준
- 만든 MCP server가 최소 한 소비자(client)에 연결된다
- 소비자가 tool discovery를 성공한다
- 실제 질의에서 MCP tool이 한 번 이상 사용된다
- 참가자가 “server를 만들고 attach했다”는 흐름을 이해한다

---

## 8. 산출물
- attach 대상 이름
- 설정 파일 또는 코드 예시
- tool discovery 확인 캡처
- 한 번 성공한 실행 transcript
- attach 중 만난 이슈와 해결 메모

---

## 9. 강의 운영 팁
- product attach는 환경 이슈가 많으므로 “문서 walkthrough + 짧은 성공 시연” 정도가 적당하다
- framework attach는 구조가 분명해서 본 수업의 메인 데모로 쓰기 좋다
- 둘 중 하나만 깊게 하고, 나머지는 비교용으로 짧게 가는 편이 시간 배분상 좋다

---

## 10. 과제와의 연결
이 랩이 사실상 이번 주 과제의 미리보기다.

### 과제 형태로 자연스럽게 이어지는 문장
- 나만의 MCP server를 하나 만든다
- 실제 agent 또는 coding agent에 붙여본다
- tool discovery / invocation screenshot 또는 transcript를 제출한다
- read/write 권한과 보안 메모를 함께 제출한다

---

## 11. 최종 메시지
이번 랩이 끝나면 참가자들은 아래를 설명할 수 있어야 한다.

- tool calling이 runtime loop라는 것
- MCP가 protocol layer라는 것
- MCP server는 tools/resources/prompts를 노출한다는 것
- client/framework/product가 이것을 소비하는 방식은 다를 수 있다는 것
- 직접 MCP server를 만들고 붙일 수 있다는 것

## 12. attach 참고 URL
### Framework attach
- OpenAI Agents SDK MCP: https://openai.github.io/openai-agents-python/mcp/
- PydanticAI MCP Client: https://pydantic.dev/docs/ai/mcp/client/
- LangChain MCP: https://docs.langchain.com/oss/python/langchain/mcp

### Product attach
- Codex MCP: https://developers.openai.com/codex/mcp
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- OpenCode MCP Servers: https://opencode.ai/docs/mcp-servers/
- Cline Adding & Configuring: https://docs.cline.bot/mcp/adding-and-configuring-servers
- goose Using Extensions: https://goose-docs.ai/docs/getting-started/using-extensions/
- Gemini CLI MCP guide: https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md
