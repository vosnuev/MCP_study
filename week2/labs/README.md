# Week 2 Labs

Week 2 수업에서 바로 써볼 수 있게 만든 Jupyter 실습 프로젝트입니다.

## 포함된 실습

- `01_harmony_style_markers_and_response_parsing.ipynb`
  작은 instruct 모델의 `chat template -> raw prompt -> token ids -> generation -> parsed text` 흐름을 직접 확인합니다.
- `02_tool_calling_with_openrouter.ipynb`
  OpenAI SDK를 OpenRouter endpoint에 붙여 `tool_calls request -> host execution -> final answer` loop를 직접 확인합니다.
- `03_memory_layer_comparison.ipynb`
  같은 client로 `first query -> second query(without memory / with memory)`를 보내며 context replay 차이를 비교합니다.
- `04_mcp_stdio_demo.ipynb`
  MCP discovery, `tools/list`, model-facing tool schema 변환, `tools/call`, final answer까지 이어지는 bridge를 확인합니다.

## 빠른 시작

```bash
uv sync --project week2/labs
cp week2/labs/.env.example week2/labs/.env
uv run --project week2/labs jupyter lab
```

Jupyter를 띄운 뒤 `week2/labs/notebooks/` 아래 노트북을 순서대로 실행하면 됩니다.

`01_harmony_style_markers_and_response_parsing.ipynb`는 Hugging Face에서 tokenizer/model을 처음 다운로드합니다. 필요하면 `HF_CHAT_TEMPLATE_MODEL` 환경 변수로 다른 chat-template 지원 모델을 지정할 수 있습니다.

## 환경 변수

`.env`에는 최소한 아래 값을 넣으면 됩니다.

```dotenv
OPENROUTER_API_KEY=...
OPENROUTER_MODEL=openai/gpt-oss-120b
```

`OPENROUTER_API_KEY`가 없으면 live API 호출 셀은 mock 예시로 동작하게 해 두었습니다. 필요하면 `OPENAI_API_KEY` / `OPENAI_MODEL` / `OPENAI_BASE_URL`로 직접 OpenAI를 fallback으로 쓸 수 있습니다.

## 참고

- 실제 비밀 값은 커밋하지 않습니다.
- `.venv/`, `.ipynb_checkpoints/`, `.env`는 루트 `.gitignore`에서 제외됩니다.
- MCP 실습은 `npx`와 네트워크가 가능한 환경을 전제로 합니다.
