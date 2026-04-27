# Week 5 Chapter Notes

이 디렉토리는 Week 5의 실제 발표/스터디용 챕터 노트를 담습니다.

기준 문서는 아래 두 개입니다.

- canonical summary: [../slide_generation/week5_tool_using_agents_research_summary.md](../slide_generation/week5_tool_using_agents_research_summary.md)
- PRD package: [../slide_generation/week5_prd/week5_README.md](../slide_generation/week5_prd/week5_README.md)

이번 주의 메인 서사는 broad한 context engineering 전체론이 아니라 아래 4단계입니다.

1. framework는 tool surface를 어떻게 제공하는가
2. 내부 runtime loop에서는 어떤 일이 일어나는가
3. MCP는 무엇이고 어떤 capability를 가지는가
4. MCP는 실제 framework/product에 어떻게 붙는가

## 파일 구성

- [week5_01_chapter1_how_frameworks_provide_tools.md](./week5_01_chapter1_how_frameworks_provide_tools.md)
- [week5_02_chapter2_common_pattern_and_tool_calling_internals.md](./week5_02_chapter2_common_pattern_and_tool_calling_internals.md)
- [week5_02_2_human_in_the_loop_and_approval_patterns.md](./week5_02_2_human_in_the_loop_and_approval_patterns.md)
- [week5_03_chapter3_mcp_protocol_server_client_capabilities.md](./week5_03_chapter3_mcp_protocol_server_client_capabilities.md)
- [week5_04_chapter4_attaching_mcp_to_agents_and_products.md](./week5_04_chapter4_attaching_mcp_to_agents_and_products.md)

## 읽기 순서

1. 먼저 [../slide_generation/week5_prd/week5_00_research_targets_and_lists.md](../slide_generation/week5_prd/week5_00_research_targets_and_lists.md) 로 비교 대상을 확정합니다.
2. 그다음 chapter 1에서 framework 겉면을 봅니다.
3. chapter 2에서 runtime loop와 tool calling internals를 봅니다.
4. chapter 2.2에서 human-in-the-loop / approval / permission gate를 별도로 봅니다.
5. chapter 3에서 MCP 자체를 protocol/capability 기준으로 분리해서 봅니다.
6. chapter 4에서 framework/product integration layer를 봅니다.
7. 마지막으로 [../labs/README.md](../labs/README.md) 와 노트북으로 실습을 연결합니다.

## 작성 원칙

- 이 노트는 slide outline보다 상세합니다.
- 설명은 가능한 한 `tool surface -> runtime -> MCP -> product integration` 흐름으로 유지합니다.
- 공식 문서를 요약하는 수준에 머물지 않고, 가능한 한 로컬에 clone된 코드베이스의 진입 파일까지 함께 적습니다.
- 실제 OSS 코드는 [../reference/README.md](../reference/README.md) 기준으로 확인합니다.
