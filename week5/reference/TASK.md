# Week 5 Reference Report Task

## 작업명

Week 5 PRD 보조 레퍼런스 리포트: 프레임워크 공통 툴 호출 내부 구조와 에이전트 제품 MCP 부착 구조 분석

## 목적

`week5/reference` 아래에 클론된 오픈소스 코드베이스를 근거로, Week 5 PRD의 두 장에서 재사용할 수 있는 구조화된 레퍼런스를 만든다.

- 프레임워크 리포트는 `week5/prd/week5_02_chapter2_common_pattern_and_tool_calling_internals.md`의 공통 패턴 설명을 보조한다.
- 에이전트 제품 리포트는 `week5/prd/week5_04_chapter4_attaching_mcp_to_agents_and_products.md`의 MCP 부착/제품 통합 설명을 보조한다.

## 산출물 체계

- `week5/reference/frameworks_reports/<source-dir>/architecture.md`
  - 소스 파일 근거
  - 런타임 객체 모델
  - 툴/MCP가 모델 호출과 실행 루프에 붙는 순서
  - PRD에 반영할 핵심 관찰점
- `week5/reference/frameworks_reports/<source-dir>/mermaid.md`
  - 단일 Mermaid 다이어그램 1개
- `week5/reference/agents_reports/<source-dir>/architecture.md`
  - 소스 파일 근거
  - 제품/호스트 런타임 객체 모델
  - MCP/툴 정의가 모델 호출, 승인, 실행, 결과 주입으로 이어지는 순서
  - PRD에 반영할 핵심 관찰점
- `week5/reference/agents_reports/<source-dir>/mermaid.md`
  - 단일 Mermaid 다이어그램 1개

## 분석 대상

프레임워크:

- `frameworks/openai-agents-python`
- `frameworks/pydantic-ai`
- `frameworks/langchain`
- `frameworks/langgraph`
- `frameworks/autogen`
- `frameworks/claude-agent-sdk-python`
- `frameworks/adk-python`
- `frameworks/crewai`

에이전트/제품:

- `agents/codex`
- `agents/opencode`
- `agents/goose`
- `agents/cline`
- `agents/gemini-cli`
- `agents/openhands`
- `agents/hermes-agent`
- `agents/openclaw`

## 작성 기준

1. 설명은 반드시 코드베이스의 구체 파일/객체를 근거로 한다.
2. 각 리포트는 런타임에서 만들어지는 주요 객체와 포함 관계를 먼저 설명한다.
3. 툴 정의가 모델 입력으로 들어가고, 모델의 툴 호출 출력이 검증/승인/디스패치/실행/결과 주입으로 이어지는 순서를 추적한다.
4. MCP가 있는 경우 MCP 서버/클라이언트/세션/워크벤치/툴셋/브리지 중 어느 객체로 표현되는지 별도로 표시한다.
5. Mermaid는 PRD 삽입을 전제로 한 한 장짜리 구조도여야 하며, 렌더링 가능성을 확인한다.

## 범위 제외

- 전체 코드베이스 API 문서화
- 벤더별 세부 모델 파라미터 비교
- 실제 MCP 서버 실행 테스트
- PRD 원문 수정

<!-- task-detail-v2 -->
## 보강 기준 v2

이번 리포트는 단순한 소스 위치 목록이 아니라, 아래 질문에 답해야 한다.

1. 개발자가 직접 만들어 넣는 객체는 무엇인가?
2. 프레임워크/제품 런타임이 내부에서 생성하거나 보강하는 객체는 무엇인가?
3. 모델에게 전달되는 DTO 또는 딕셔너리에는 어떤 필드가 들어가는가?
4. 모델 출력의 tool call DTO가 어느 객체에서 파싱되고 어느 dispatcher로 전달되는가?
5. tool result 또는 observation이 어떤 형태로 history/context/session에 다시 들어가는가?
6. context management는 사용자가 제공하는 history/state/deps와 런타임이 관리하는 memory/checkpoint/session 중 어디에 위치하는가?
7. Mermaid 문서는 한 장짜리 구조도 아래에 노드 역할, ownership, 화살표 payload 설명을 붙인다.
