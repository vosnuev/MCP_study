# Week 5 Notebooks

Week 5 실습 노트북을 여기에 추가합니다.

## 추천 노트북

- `01_tool_schema_parsing_execution_runtime_loop.ipynb`
  framework 없이 tool runtime loop를 직접 구현하는 notebook
- `02_mcp_server_call_flow_preview.ipynb`
  MCP discovery / invocation을 설명하는 보조 notebook이 필요할 때 추가

## 권장 규칙

- 파일명은 `01_...ipynb`, `02_...ipynb`처럼 순서를 고정합니다.
- README와 노트북 제목을 같은 흐름으로 맞춥니다.
- 공통 helper는 가능하면 `../lab_utils.py`로 뺍니다.
- Lab 1은 mock runtime부터 시작하고, 외부 API 의존성은 최대한 뒤로 미룹니다.
