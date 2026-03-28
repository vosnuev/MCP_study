# Week 2 Labs

Week 2 수업에서 바로 써볼 수 있게 만든 Jupyter 실습 프로젝트입니다.

## 포함된 실습

- `01_tool_calling_with_openrouter.ipynb`
  `OpenRouter + OpenAI 모델`을 사용해 tool calling loop를 직접 확인합니다.
- `02_memory_layer_comparison.ipynb`
  같은 질문을 `history 없음 / history 있음` 두 경우로 비교합니다.
- `03_mcp_stdio_demo.ipynb`
  `npx @modelcontextprotocol/server-filesystem`를 stdio로 띄우고 `initialize -> tools/list -> call_tool`까지 확인합니다.
- `04_tokenizer_and_harmony_markers.ipynb`
  토크나이저와 marker/tag가 토큰 분포를 어떻게 바꾸는지 확인합니다.

## 빠른 시작

```bash
uv sync --project week2/labs
cp week2/labs/.env.example week2/labs/.env
uv run --project week2/labs jupyter lab
```

Jupyter를 띄운 뒤 `week2/labs/notebooks/` 아래 노트북을 순서대로 실행하면 됩니다.

## 환경 변수

`.env`에는 최소한 아래 값을 넣으면 됩니다.

```dotenv
OPENROUTER_API_KEY=...
OPENROUTER_MODEL=openai/gpt-4.1-mini
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

`OPENROUTER_API_KEY`가 없으면 live API 호출 셀은 mock 예시로 동작하게 해 두었습니다.

## 참고

- 실제 비밀 값은 커밋하지 않습니다.
- `.venv/`, `.ipynb_checkpoints/`, `.env`는 루트 `.gitignore`에서 제외됩니다.
- MCP 실습은 `npx`와 네트워크가 가능한 환경을 전제로 합니다.
