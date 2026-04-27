# Week 5 Notebooks

Week 5 실습 노트북은 `../prd`의 PRD 순서를 따릅니다.

## 포함된 노트북

- `01_langchain_openrouter_tool_agent.ipynb`
  LangChain + OpenRouter로 가장 단순한 tool-using agent를 만들고, key가 없을 때는 live call을 skip하면서 tool surface와 prompt rendering을 확인합니다.
- `02_minimal_tool_calling_runtime.ipynb`
  framework/SDK 없이 OpenRouter chat completions를 직접 호출하고 schema, parsing, validation, dispatch, result injection loop를 직접 구현합니다.
- `03_python_stdio_mcp_server_debugging.ipynb`
  `week5/assignment/template`의 MCP server를 읽고 Python SDK smoke test, Inspector/Postman 디버깅 흐름을 확인합니다.
- `04_attach_mcp_to_agent_or_coding_agent.ipynb`
  만든 MCP server를 PydanticAI 같은 framework 또는 Codex CLI 같은 product에 붙이는 예시를 봅니다.

## 권장 규칙

- 파일명은 PRD 순서와 같은 `01_...ipynb`, `02_...ipynb` 순서를 유지합니다.
- README와 노트북 제목을 같은 흐름으로 맞춥니다.
- `materials/01_lab`은 Lab 1에서 사용하는 Jinja system prompt asset을 둔 위치입니다.
- `materials/03_lab/postman_stdio_mcp_setup.md`는 Lab 3 Postman STDIO MCP 테스트용 복사/붙여넣기 JSON과 server capability 메모입니다.
- 공통 helper는 가능하면 `../lab_utils.py`로 뺍니다.
- 외부 API key가 필요한 부분은 optional live cell로 두고, key가 없어도 schema/validation/result injection 같은 local runtime 단계는 확인할 수 있게 둡니다.
