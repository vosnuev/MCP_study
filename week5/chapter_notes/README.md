# Week 5 Chapter Notes

Week 5는 아래 순서로 가는 것이 가장 좋습니다.

## 읽기 순서

### 0. 전체 개요
- 이번 주의 큰 질문, 3-part 구조, lab/과제 연결을 먼저 잡습니다.
- 파일: [week5_overview_context_engineering_for_tool_using_agents.md](./week5_overview_context_engineering_for_tool_using_agents.md)

### Ch1. Week 2 recap + context engineering recap
- LLM은 실행하지 않고, runtime이 실행한다는 구조를 다시 고정합니다.
- Prompting보다 큰 문제로서 context engineering을 정의합니다.
- 파일: [week5_ch01_week2_recap_and_context_engineering.md](./week5_ch01_week2_recap_and_context_engineering.md)

### Ch2. Tool schema / parsing / execution runtime loop
- schema, parsing, validation, dispatcher, result reinjection을 일반론으로 설명합니다.
- framework를 보기 전에 공통 lifecycle을 잡습니다.
- 파일: [week5_ch02_tool_schema_and_runtime_loop.md](./week5_ch02_tool_schema_and_runtime_loop.md)

### Ch3. Python framework patterns
- OpenAI Agents SDK, PydanticAI, LangGraph에서 위 lifecycle이 어디에 구현되는지 비교합니다.
- 파일: [week5_ch03_framework_patterns_openai_agents_pydanticai_langgraph.md](./week5_ch03_framework_patterns_openai_agents_pydanticai_langgraph.md)

### Ch4. MCP client / server lifecycle
- host, client, server, external system의 경계를 잡고 initialize, capability negotiation, tools/list, tools/call을 설명합니다.
- 파일: [week5_ch04_mcp_client_server_lifecycle_and_capabilities.md](./week5_ch04_mcp_client_server_lifecycle_and_capabilities.md)

### Ch5. Coding agent CLI case studies
- Codex, Claude Code, OpenCode, Goose, Cline 같은 툴에서 config, instructions, permission, MCP registration이 어디에 붙는지 봅니다.
- 파일: [week5_ch05_coding_agent_cli_context_and_mcp_registration.md](./week5_ch05_coding_agent_cli_context_and_mcp_registration.md)

## Appendix

### Reference reading guide
- 실제 OSS 코드베이스를 뜯어볼 때 어떤 질문으로 읽을지 정리합니다.
- 파일: [week5_appendix_reference_repo_reading_guide.md](./week5_appendix_reference_repo_reading_guide.md)

## 실습 연결

- framework 없이 tool runtime을 직접 구현하는 lab은 [../labs/README.md](../labs/README.md)에서 다룹니다.
- Python stdio MCP server를 직접 만들고 coding agent에 붙이는 과제도 [../labs/README.md](../labs/README.md)에 붙여서 관리합니다.
