# Week 5 Assignment

Week 5 과제는 직접 만든 **local stdio MCP server**를 실제 agent 또는 coding agent에 붙여 보는 흐름으로 진행합니다.

## 목표

- 공식 Python MCP SDK로 local stdio MCP server를 만든다.
- tools, resources, prompts capability를 모두 노출한다.
- Model Context Protocol Inspector 또는 Postman으로 discovery / invocation을 디버깅한다.
- Codex, Claude Code, Gemini CLI, OpenCode, Cline, goose 또는 agent framework 중 하나에 연결한다.
- 최종적으로 실제 client에서 tool discovery와 tool invocation이 되는 장면을 남긴다.

## 구현 선택지

기본 안내는 Model Context Protocol의 공식 Python SDK인 `mcp[cli]` 기준입니다. 다만 과제의 핵심은 특정 라이브러리를 외우는 것이 아니라 **MCP server capability를 직접 정의하고 client가 discovery / invocation하는 흐름을 경험하는 것**입니다.

따라서 아래 중 하나를 선택해도 됩니다.

- 공식 Python SDK 사용
  가장 표준적인 경로입니다. `mcp.server.fastmcp.FastMCP` 또는 low-level server API를 사용합니다.
- PrefectHQ FastMCP 사용
  공식 SDK 안의 `FastMCP`와 이름이 비슷하지만, 별도 패키지로 발전한 Python MCP framework입니다. 더 많은 server/client 편의 기능을 쓰고 싶을 때 선택할 수 있습니다.
- FastAPI-MCP 사용
  이미 FastAPI app이나 endpoint가 있다면 이를 MCP tools로 노출하는 방식으로 진행할 수 있습니다.
- 다른 Python MCP server framework 사용
  사용해도 됩니다. 대신 제출물에 사용한 framework 이름, 설치 방법, 공식 문서 또는 GitHub 링크를 함께 적으세요.

어떤 선택지를 고르든 최소 요구사항은 동일합니다.

- tool 2개 이상
- resource 1개 이상
- prompt 1개 이상
- Inspector 또는 Postman으로 discovery / invocation 확인
- 실제 agent 또는 coding agent에 연결한 증거

## 데모 방식 선택지

최종 데모는 둘 중 하나로 진행하면 됩니다.

- Product attach
  Codex, Claude Code, Gemini CLI, OpenCode, Cline, goose처럼 본인이 사용하는 coding agent product에 stdio MCP server를 등록합니다.
- Agent attach
  PydanticAI, LangChain, OpenAI Agents SDK 같은 Python agent framework로 작은 agent를 만들고, 그 agent에 MCP server를 붙여서 tool 사용 장면을 보여줍니다.

둘 다 허용합니다. 중요한 것은 MCP server가 client에게 capability를 노출하고, client가 실제로 tool을 discover / invoke하는 흐름입니다.

## 템플릿

- [template](./template)
  수업 중 설명과 데모를 위한 참고 예시입니다.
- [workspace](./workspace)
  실제 과제를 작성할 작업 공간입니다. 이 디렉토리에서 `uv sync`를 실행하고 코드를 수정합니다.

## 진행 순서

1. [template](./template)을 읽으면서 공식 Python MCP SDK / FastMCP 선언 방식을 이해한다.
2. [workspace](./workspace)에서 본인 MCP server 코드를 작성한다.
3. `uv`로 local stdio server가 실행되는지 확인한다.
4. Inspector 또는 Postman으로 tools / resources / prompts가 보이는지 확인한다.
5. 본인이 사용하는 agent 또는 coding agent에 stdio MCP server를 등록한다.
6. 실제 질의에서 MCP tool이 한 번 이상 호출되는 transcript 또는 screenshot을 남긴다.

## 제출물

- MCP server 코드 또는 repository 링크
- tool / resource / prompt 목록
- agent 또는 coding agent 연결 설정
- discovery / invocation transcript 또는 screenshot
- read/write 권한과 보안상 주의점 메모

## 참고 링크

### MCP server 구현

- [Model Context Protocol Python SDK GitHub](https://github.com/modelcontextprotocol/python-sdk)
- [Model Context Protocol: Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)
- [PrefectHQ FastMCP GitHub](https://github.com/prefecthq/fastmcp)
- [FastMCP documentation](https://gofastmcp.com)
- [FastAPI-MCP GitHub](https://github.com/tadata-org/fastapi_mcp)
- [FastAPI-MCP documentation](https://fastapi-mcp.tadata.com)

### Agent attach 예시

- [PydanticAI MCP client](https://pydantic.dev/docs/ai/mcp/client/)
- [LangChain MCP](https://docs.langchain.com/oss/python/langchain/mcp)
- [OpenAI Agents SDK MCP](https://openai.github.io/openai-agents-python/mcp/)
