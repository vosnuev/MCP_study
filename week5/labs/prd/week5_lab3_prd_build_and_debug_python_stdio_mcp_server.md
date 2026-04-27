# Lab 3 PRD
## Python SDK + uv로 간단한 STDIO MCP Server 만들고 Inspector / Postman으로 디버깅하기

---

## 1. 목적
이번 랩의 목적은 **MCP 서버 자체를 손으로 만들고, 실제로 디버깅하는 경험**을 주는 것이다.

참가자가 이 랩을 끝내면 아래를 이해해야 한다.

- MCP server는 그냥 추상 개념이 아니라 실제 프로세스/서버다
- tools / resources / prompts capability를 어떻게 노출하는지 볼 수 있다
- stdio 기반 로컬 서버를 만드는 최소 패턴을 알 수 있다
- Inspector/Postman으로 MCP 서버를 테스트하는 법을 안다

---

## 2. 이번 랩에서 만들 것
Python SDK 기반의 매우 작은 MCP server를 만든다.

### 기본 목표
- transport: stdio
- file: `sample_mcp.py` 또는 `main.py`
- capability:
  - tool 1개 이상
  - resource 1개 이상
  - prompt 1개 이상
- Inspector / Postman으로 확인

---

## 3. 왜 stdio로 시작하나
- local CLI / editor / coding agent에 붙이기 쉽다
- OAuth/auth 설계 부담이 적다
- subprocess로 띄우는 그림을 바로 보여주기 좋다
- 이번 주 과제 기본 난이도로 적합하다

---

## 4. 최소 capability 설계안
### Tool
예시:
- `search_notes(query: str) -> str`
- `get_week_outline(week: int) -> str`

### Resource
예시:
- `notes://week/2`
- `notes://week/5`

### Prompt
예시:
- `weekly_recap`
- `make_assignment_draft`

> 꼭 production-grade일 필요는 없고,<br>
> “MCP server는 tool만이 아니라 resource/prompt도 줄 수 있다”는 게 드러나면 된다.

---

## 5. 구현 단계
### Step 1. 서버 스켈레톤 생성
- Python SDK 설치
- uv 환경 준비
- FastMCP 또는 공식 Python SDK 방식으로 기본 app 생성

### Step 2. Tool 추가
- 단순한 읽기형 tool 하나 추가
- 입력 schema가 보이도록 parameter를 명확히 둠

### Step 3. Resource 추가
- URI 형태로 읽을 수 있는 리소스 하나 추가

### Step 4. Prompt 추가
- arguments를 받을 수 있는 prompt template 하나 추가

### Step 5. 실행
- 로컬에서 stdio 서버 실행

### Step 6. Inspector 디버깅
- tool discovery
- prompt/resource listing
- invocation test

### Step 7. Postman 확인
- MCP request 만들기
- local/stdio 또는 remote 예시와 비교
- “이게 실제 서버로 테스트되는구나” 감각 주기

---

## 6. 핵심 학습 포인트
- MCP server capability는 tools만이 아니다
- initialize / discovery / invocation 흐름을 눈으로 확인할 수 있다
- Inspector는 MCP 개발의 표준 디버깅 도구에 가깝다
- Postman은 MCP request / server testing 도구로도 활용 가능하다

---

## 7. 산출물
- `sample_mcp.py`
- 실행 명령 예시
- Inspector 캡처 또는 실행 로그
- Postman request 예시 또는 캡처
- capability 3종(tool/resource/prompt) 확인 결과

---

## 8. 성공 기준
- 서버가 실행된다
- Inspector에서 최소 1개 tool이 보인다
- resource / prompt 중 최소 1개 이상도 확인된다
- tool 호출 결과를 실제로 확인한다

---

## 9. 실패했을 때 확인할 체크리스트
- server command가 맞는가
- stdio transport로 실행되고 있는가
- tool/resource/prompt registration이 되었는가
- Inspector command가 올바른가
- env/path 문제가 없는가
- Postman local vs remote 설정을 혼동하지 않았는가

---

## 10. 강의 운영 팁
- 너무 복잡한 예제보다 capability를 다 보여주는 “작은 서버”가 낫다
- 한 파일짜리 예제가 오히려 교육적으로 좋다
- Inspector를 먼저 보여주고, Postman은 “대안/보조 디버깅 도구”로 붙이는 편이 자연스럽다

---

## 11. 후속 연결
이 랩의 자연스러운 다음 질문은 이것이다.

> “좋아, MCP server를 만들고 디버깅도 해봤어.<br>
> 그러면 이걸 실제 agent framework나 coding agent product에는 어디에 어떻게 붙이지?”

그 질문이 Lab 4 / Chapter 4로 이어진다.

## 12. 구현 참고 URL
- MCP Build Server: https://modelcontextprotocol.io/docs/develop/build-server
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- MCP Inspector: https://modelcontextprotocol.io/docs/tools/inspector
- Postman MCP server overview: https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/overview
- Postman local MCP server: https://learning.postman.com/docs/developer/postman-api/postman-mcp-server/postman-mcp-local-server
