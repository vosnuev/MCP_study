# Template Engine Samples

이 디렉토리는 `02_prompt_templating_with_jinja2.ipynb`에서 사용하는 Jinja2 샘플 모음입니다.

구성은 일부러 "실전에서 prompt를 자산처럼 관리한다면 어떻게 쪼갤까" 기준으로 나눴습니다.

- `layouts/base_agent_prompt.j2`
  공통 뼈대 템플릿입니다.
- `advanced_agent_prompt.j2`
  `extends`, `include`, `macro`, `namespace`, `format switch`가 한 번에 보이도록 만든 예시입니다.
- `partials/_blocks.j2`
  section / bullet rendering용 macro 모음입니다.
- `partials/_tool_policy.j2`
  enabled tool만 렌더링하고 개수를 세는 partial입니다.
- `partials/_grounding_policy.j2`
  allowed source와 citation policy를 넣는 partial입니다.
- `partials/_output_contract.j2`
  `markdown / json / xml / plain`으로 output contract를 바꾸는 partial입니다.

핵심 포인트는 두 가지입니다.

1. prompt도 반복되는 section은 partial과 macro로 빼면 재사용성이 올라갑니다.
2. 템플릿 엔진은 강력하지만, business logic 전체를 템플릿 안으로 밀어 넣는 용도로 쓰면 오히려 prompt가 관리 불가능해집니다.
