# Chapter 3. Prompt templating

## 이 장의 핵심 메시지
- prompt templating의 핵심 동기는 멋있음이 아니라 `DRY + 재사용성 + runtime variability`입니다.
- 한두 개의 고정 prompt라면 inline string이나 `txt` / `md` 파일로도 충분합니다.
- 하지만 사용자별 설정, tool on/off, retrieval 결과, examples loop, output format switch가 붙기 시작하면 텍스트를 조립 가능한 자산으로 관리해야 합니다.

## 1. 템플릿 엔진이 필요한 순간
- 같은 지시문을 여러 agent / workflow에서 반복할 때
- 사용자 프로필이나 tenant 설정에 따라 일부 섹션만 켜고 끌 때
- examples를 리스트로 돌려 넣어야 할 때
- `markdown / json / xml`처럼 output contract를 전환해야 할 때
- 공통 section, partial, macro를 버전 관리해야 할 때

## 2. 템플릿 엔진이 보통 제공하는 기능
- 변수 치환: `{{ variable }}`
- 조건문: `{% if %}`
- 반복문: `{% for %}`
- include / import / partial
- macro / inheritance
- custom filter / test
- whitespace control
- undefined variable 정책

## 3. 왜 Week 3에서는 Jinja2를 기준 예시로 두는가
- Python 생태계에서 가장 익숙한 범용 텍스트 템플릿 엔진 중 하나입니다.
- include, import, macro, inheritance, custom filter, `StrictUndefined`, sandbox까지 문서화가 잘 되어 있습니다.
- prompt 실습에 필요한 기능을 거의 모두 갖추고 있습니다.

## 4. Jinja2 말고도 어떤 엔진들이 있는가
- Jinja2: Python 쪽의 기본 선택지
- Mako: 더 강력하지만 템플릿 안으로 로직이 새기 쉬움
- Liquid: end-user editable template surface에서 자주 검토
- Mustache / Handlebars: logic-less 또는 helper 중심 render 계약에 적합
- Nunjucks: JS 쪽의 Jinja-like 엔진

## 5. 실무 선택 원칙
- 데이터 shaping은 코드에서 하고, 텍스트 조립만 템플릿에 맡깁니다.
- 누락된 변수를 조용히 삼키지 않도록 `StrictUndefined` 같은 실패-빠른 정책을 씁니다.
- 반복되는 section은 partial / macro / base template로 분리합니다.
- user-authored template를 허용한다면 범용 엔진보다 제한된 surface의 엔진을 먼저 검토하는 편이 안전합니다.
- 템플릿 엔진이 있어도 eval, harness, caching 설계는 별개로 필요합니다.

## 6. Prompt templating과 prompt caching의 연결
- static prefix: role, global rule, output contract, stable examples
- dynamic suffix: user query, live context, retrieved snippets
- 템플릿을 잘 설계하면 재사용성, 유지보수성, 실험 편의성뿐 아니라 cache hit 가능성도 같이 개선할 수 있습니다.

## 7. 실습 연결
- 노트북: [../labs/notebooks/02_prompt_templating_with_jinja2.ipynb](../labs/notebooks/02_prompt_templating_with_jinja2.ipynb)
- 템플릿 샘플: [../labs/prompts/template_engine_samples/](../labs/prompts/template_engine_samples/)
- 추가 영상 레퍼런스: [YouTube](https://www.youtube.com/watch?v=OraYXEr0Irg)

## 참고 자료
- Jinja docs  
  https://jinja.palletsprojects.com/en/stable/
- Jinja template designer docs  
  https://jinja.palletsprojects.com/en/stable/templates/
- Jinja StrictUndefined  
  https://jinja.palletsprojects.com/en/stable/api/#jinja2.StrictUndefined
- Jinja sandbox  
  https://jinja.palletsprojects.com/en/stable/sandbox/
- Mako docs  
  https://www.makotemplates.org/
- Shopify Liquid docs  
  https://shopify.dev/docs/api/liquid
- Mustache manual  
  https://mustache.github.io/
- Handlebars guide  
  https://handlebarsjs.com/guide/
- Nunjucks templating  
  https://mozilla.github.io/nunjucks/templating
