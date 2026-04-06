# Week 3 Labs

Week 3 수업에서 바로 써볼 수 있게 만든 Jupyter 실습 프로젝트입니다.

## 포함된 실습

- `notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb`
  같은 user request, 같은 model, 같은 tool을 두고 internal prompt만 바꿨을 때 결과가 어떻게 달라지는지 비교합니다.
- `notebooks/02_prompt_templating_with_jinja2.ipynb`
  inline hardcoded string과 Jinja2 템플릿 기반 prompt asset을 비교하면서, partial / macro / inheritance / format switch / `StrictUndefined`가 왜 필요한지 살펴봅니다.

## 빠른 시작

```bash
uv sync --project week3/labs
cp week3/labs/.env.example week3/labs/.env
uv run --project week3/labs jupyter lab
```

Jupyter를 띄운 뒤 아래 노트북을 실행하면 됩니다.

- `week3/labs/notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb`
- `week3/labs/notebooks/02_prompt_templating_with_jinja2.ipynb`

## 환경 변수

`.env`에는 최소한 아래 값을 넣으면 됩니다.

```dotenv
OPENROUTER_API_KEY=...
OPENROUTER_MODEL=qwen/qwen3-8b
```

`OPENROUTER_API_KEY`가 없으면 노트북은 mock 결과를 사용합니다. 구조와 평가 흐름은 그대로 볼 수 있고, live 비교는 API 키를 넣으면 됩니다.

## 실습 의도

- "좋은 prompt는 길다"를 보여주려는 것이 아닙니다.
- 핵심은 `tool description`, `tool-use instruction`, `output contract`, `self-check`가 실제로 모델 행동을 바꾸는지 보는 것입니다.
- 이 실습은 Chapter 1의 "같은 모델, 다른 internal prompt"와 Chapter 2의 "tool instruction도 prompt다"를 바로 연결합니다.
- 새 templating 실습은 Chapter 3의 "prompt도 재사용 가능한 소프트웨어 자산으로 관리할 수 있는가"를 바로 보여줍니다.
