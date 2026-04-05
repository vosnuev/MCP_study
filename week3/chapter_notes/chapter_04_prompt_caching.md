# Chapter 4. Prompt caching

## 이 장의 핵심 메시지
- prompt caching은 프롬프트를 예쁘게 쓰는 방법론이 아니라, prefix를 어떻게 배치하면 비용과 latency가 줄어드는가의 문제입니다.
- 대부분의 벤더는 같은 prefix가 반복될 때 prefill 계산을 재사용합니다.
- 따라서 개발자 관점의 핵심 질문은 세 가지입니다.
  1. 어떤 조건에서 cache hit가 나는가
  2. hit가 나면 왜 빨라지고 왜 싸지는가
  3. 벤더별 surface는 어떻게 다른가

## 1. 먼저 기억해야 할 한 줄
- static prefix는 앞에, dynamic suffix는 뒤에 둡니다.
- 같은 내용이라도 앞부분이 조금만 달라지면 cache hit가 깨질 수 있습니다.
- prompt structure는 품질뿐 아니라 운영 비용과 응답 속도에도 직접 영향을 줍니다.

## 2. OpenAI는 prompt caching을 어떻게 설명하는가
- OpenAI는 prompt caching이 latency를 최대 80%, input token cost를 최대 90%까지 줄일 수 있다고 설명합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- exact prefix match가 필요하며, static content는 앞에 두고 variable content는 뒤에 두라고 권장합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 자동 캐싱은 `1024 tokens` 이상에서 활성화되고, `usage.prompt_tokens_details.cached_tokens`로 hit 규모를 확인할 수 있습니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 요청은 초기 prefix hash 기준으로 라우팅되고, `prompt_cache_key`를 주면 hit rate 개선에 도움이 됩니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 기본 in-memory retention은 보통 `5~10분 inactivity`, extended caching은 `24시간`까지 가능합니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching))
- 현재 OpenAI pricing은 model별 cached input price를 별도로 두고 있습니다. ([OpenAI API pricing](https://openai.com/api/pricing/))

## 3. Build Hour 영상이 보강해 주는 포인트
- 영상은 prompt caching을 `compute reuse`라고 설명합니다. (`03:15~04:04`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- caching은 `1024 tokens`부터 시작하고 이후 `128-token blocks` 단위로 확장된다고 설명합니다. (`03:45~04:04`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- cache hit에는 contiguous prefix가 필요하다고 강조합니다. (`03:56~04:04`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- 시스템 프롬프트, 이미지, 오디오, 메시지처럼 이전에 보낸 입력 전체를 prefix로 생각해야 한다고 설명합니다. (`03:30~03:40`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))
- 긴 prompt에서는 uncached 대비 약 `67% faster` 사례를 보여 주고, `prompt_cache_key`로 routing group을 세분화하는 데모도 소개합니다. (`05:41~06:24`, `15:36~16:39`) ([Build Hour: Prompt Caching](https://www.youtube.com/watch?v=tECAkJAI_Vk))

## 4. 다른 벤더는 어떻게 다른가

### Anthropic
- automatic caching과 explicit cache breakpoints를 모두 제공합니다. ([Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- `5m / 1h` TTL, breakpoint, invalidation 규칙을 매우 자세히 공개합니다. ([Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- cache read는 매우 싸지만 cache write는 무료가 아닙니다. ([Anthropic pricing docs](https://docs.anthropic.com/en/docs/about-claude/pricing))

### Gemini
- implicit caching과 explicit caching을 분리합니다. ([Gemini API caching](https://ai.google.dev/gemini-api/docs/caching))
- implicit은 자동이지만 guaranteed savings가 없고, explicit은 guaranteed savings 대신 storage price까지 드러냅니다. ([Gemini API caching](https://ai.google.dev/gemini-api/docs/caching), [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing))
- common content를 prompt 앞쪽에 두라고 권장합니다. ([Gemini API caching](https://ai.google.dev/gemini-api/docs/caching))

### xAI
- 자동 캐싱 중심이고, messages array의 시작부터 exact prefix를 봅니다. ([xAI prompt caching overview](https://docs.x.ai/developers/advanced-api-usage/prompt-caching), [xAI prompt caching: how it works](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works))
- `x-grok-conv-id` 또는 `prompt_cache_key`로 routing hit rate를 높이라고 권장합니다. ([xAI prompt caching: best practices](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices))
- eviction이나 routing 때문에 best-effort라는 점을 분명히 밝힙니다. ([xAI prompt caching: how it works](https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works))

## 5. 기술적으로는 무엇이 캐시되는가

### 생성 중의 KV cache
- 같은 request 안에서 token을 하나씩 생성할 때 이전 attention 계산을 재사용하는 기본 최적화입니다. ([Hugging Face cache explanation](https://huggingface.co/docs/transformers/cache_explanation), [Hugging Face KV cache](https://huggingface.co/docs/transformers/kv_cache))

### request 간 prompt caching
- 서로 다른 request 사이에서 같은 prefix의 prefill 결과를 재사용하는 것에 가깝습니다. ([OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching), [Hugging Face KV cache](https://huggingface.co/docs/transformers/kv_cache))
- 이 장에서는 "한 request 안의 재사용"과 "여러 request 사이의 prefix 재사용"을 구분해서 이해하면 충분합니다.

## 6. 어디에서 비용을 아끼는가
- 입력을 token으로 바꾸고
- 긴 prefix를 prefill 하고
- attention layer에서 KV를 만들고
- 이후 새 token을 decode 하는 과정 중,
- prompt caching이 가장 큰 이득을 주는 부분은 긴 prefix prefill 구간입니다.

## 7. 그래서 prompt를 어떻게 배치해야 하는가
- 앞에 둘 것
  - system prompt
  - long examples
  - tool definitions
  - large reference docs
  - stable output contract
- 뒤에 둘 것
  - user query
  - request-specific context
  - timestamp
  - retrieval snippets
  - volatile metadata

## 참고 자료
- OpenAI prompt caching guide  
  https://developers.openai.com/api/docs/guides/prompt-caching
- OpenAI API pricing  
  https://openai.com/api/pricing/
- Anthropic prompt caching  
  https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Anthropic pricing docs  
  https://docs.anthropic.com/en/docs/about-claude/pricing
- Gemini API caching  
  https://ai.google.dev/gemini-api/docs/caching
- Gemini API pricing  
  https://ai.google.dev/gemini-api/docs/pricing
- xAI prompt caching overview  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching
- xAI prompt caching: how it works  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works
- xAI prompt caching: best practices  
  https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices
- Hugging Face cache explanation  
  https://huggingface.co/docs/transformers/cache_explanation
- Hugging Face KV cache  
  https://huggingface.co/docs/transformers/kv_cache
