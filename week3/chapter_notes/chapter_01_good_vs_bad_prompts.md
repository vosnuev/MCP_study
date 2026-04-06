# Chapter 1. 좋은 prompt / 나쁜 prompt 비교

## 이 장의 핵심 메시지
- prompting은 "문장력"이 아니라, 모델에게 어떤 정보를 어떤 제약과 형식으로 줄지 설계하는 제어 인터페이스입니다.
- production에서는 frontier model 하나로 모든 문제를 밀어붙이기 어렵기 때문에, 작은 모델과 제한된 예산 안에서 동작을 안정화하는 prompt 설계가 중요합니다.
- 같은 user request라도 instruction, context, format, done criteria가 다르면 결과의 정확성, 형식 준수, honesty, 비용이 달라집니다.

## 왜 이 장을 먼저 다루는가
- 개발자 입장에서 중요한 질문은 "프롬프트를 길게 썼는가?"가 아니라 "어떤 정보를 어떤 구조로 넣어야 모델이 덜 헷갈리고, 덜 거짓말하고, 덜 돈을 쓰는가?"입니다.
- prompting은 context engineering의 가장 직접적인 레이어입니다.
- agent 문맥에서는 tool description, tool schema, output contract, host runtime rule도 넓은 의미의 prompt layer로 봐야 합니다.

## 왜 production / agent setting에서 더 중요해지는가
- 서비스에서는 항상 가장 비싼 reasoning model만 쓸 수 없습니다. 비용과 latency가 직접 제품 제약이 됩니다.
- Artificial Analysis는 reasoning workload가 `~10x tokens/query`, agent workload가 `~20x requests/use`까지 커질 수 있다고 설명합니다. ([Artificial Analysis State of AI: 2025 Year-End Edition](https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf))
- 따라서 prompting의 실무적 의미는 "좋은 모델 하나 쓰면 끝"이 아니라, 제한된 예산 안에서 작은 모델의 행동을 얼마나 잘 설계할 수 있는가에 가깝습니다.

## 이 장에서 보여주고 싶은 실제 문제
- 품질 문제: 같은 요청인데도 내부 prompt에 따라 정확성, 형식, 환각, 누락이 달라집니다.
- 비용 문제: prompt를 잘 설계하면 더 싼 모델에서도 꽤 괜찮은 성능을 끌어낼 수 있습니다.
- agentic intelligence 문제: 길게 생각하는 것보다, 적절한 tool을 올바른 순서로 호출하고 결과를 다시 반영하는 능력이 더 중요할 수 있습니다.
- 디버깅 문제: 실패 원인을 모델 탓으로만 돌리지 말고 `model capability`, `prompt contract`, `tool wiring / retrieval / runtime`, `eval 설계`를 분리해서 봐야 합니다.
- 안전 문제: prompt injection, system prompt leakage, tool poisoning 같은 공격 표면도 여기서 시작됩니다.

## Scope 
- "프롬프트를 잘 써야 한다"를 개발자 언어로 바꾸면, "작은 모델을 production에서 덜 망하게 만드는 명세와 제약을 설계해야 한다"가 됩니다.
- 중요한 것은 모델이 틀렸다는 감상이 아니라, 어떤 instruction이 없어서 이런 실패가 났는지 설명 가능해야 한다는 점입니다.

## 케이스 스터디: 네이버 AI 쇼핑 / 스마트스토어 검색
- 네이버 공식 서비스 소개는 `네이버플러스 스토어`와 `AI 쇼핑 가이드`를 AI 추천 기술 기반의 개인화 상품 추천과 탐색 지원으로 설명합니다. ([NAVER commerce service](https://www.navercorp.com/service/commerce))
- 짧고 탐색형인 요청은 그럴듯하게 처리할 수 있어도, 브랜드별 대량 수집 + 통계 + 스펙 비교 + 추천처럼 긴 workflow는 흔들릴 수 있습니다.
- 이 사례는 "대형 서비스도 모든 요청을 frontier reasoning model로 무제한 처리하기 어렵고, 실제 서비스는 prompt / workflow / cost 제약 안에서 타협한다"는 점을 보여주기 좋습니다. ([Artificial Analysis State of AI: 2025 Year-End Edition](https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf))

### 시연용 짧은 요청
```text
32인치 QHD 모니터 추천해줘. 사무용이랑 영상 시청용으로 쓸 거고, 가성비 좋은 모델 위주로 보고 싶어.
```

### 시연용 긴 요청
```text
나는 32인치 QHD 모니터를 찾고 있어. 한성, LG, 삼성, 알파스캔, 델, 필립스, 뉴싱크 같은 브랜드를 대상으로 각각 검색해서 가격이 낮은 순서부터 높은 순서까지 20개씩 정리해 줘,
그 다음 각 브랜드별 평균 가격, 최소값, 최대값을 계산하고, 각 몇개씩 찾았는지, 너가 찾은 전체 모델들의 개수와 전체 분포, 주사율/패널 종류/밝기/HDR 지원/스피커 유무/베사홀/AS 특징 
같은 스펙을 비교하는 표를 만들어 줘. 마지막에는 이 데이터를 바탕으로 진짜 가성비가 좋은 모델을 각 브랜드별로 5개 추천하고, 왜 그 모델이 가격 대비 괜찮은지에 대해 우리가 만든 표와 같이 분석해서 설명해 줘.
```

### 이 케이스에서 던질 질문
- 이 요청은 한 번의 검색 응답으로 처리해야 하는가, 아니면 여러 단계 workflow로 분해해야 하는가?
- 모델은 먼저 추천을 시작해야 하는가, 아니면 범위 축소 질문을 먼저 던져야 하는가?
- prompt에서 검색 개수 상한, 근거 테이블 우선 생성, tool result 밖 내용 추정 금지, 범위가 크면 축소 질문 같은 규칙을 주면 행동이 얼마나 달라지는가?

## Lab 1 연결
- 실험 질문: 같은 user request를 넣고 system / developer prompt만 바꾸면 행동이 얼마나 달라지는가?
- 통제 변수: user request, temperature, model, tool set은 동일하게 둡니다.
- 변경 변수: internal prompt contract만 바꿉니다.
- 실습 노트북: [../labs/notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb](../labs/notebooks/01_prompt_ab_test_with_qwen3_8b.ipynb)

## 이 장의 caution
- [LLM benchmark 점수는](https://artificialanalysis.ai/) 초기 후보를 고르는 참고자료이지, 곧바로 product quality를 보장하지 않습니다.
- single demo는 감각을 주는 데모이고, benchmark / eval은 반복 가능한, 판단 근거입니다.
- 그래서 Chapter 1은 느낌으로 끝나면 안 되고, 뒤의 harness / eval 이야기로 이어져야 합니다. ([Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents))

## 참고 자료
- Artificial Analysis State of AI: 2025 Year-End Edition  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/2025-Year-End-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- Artificial Analysis State of AI Q3 2025  
  https://artificialanalysis.ai/downloads/state-of-ai/2025/Q3-2025-Artificial-Analysis-State-of-AI-Highlights-Report.pdf
- Anthropic: Effective context engineering for AI agents  
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- OWASP Top 10 for LLM Applications  
  https://owasp.org/www-project-top-10-for-large-language-model-applications/
