# [AI Agent Study] Week 3 학습 자료
## 주제: Prompting, Context Engineering, Prompt Harness, 그리고 Prompting의 한계 이후

> 이번 주 핵심 메시지  
> **프롬프트는 “말을 잘 거는 기술”이 아니라, 모델에게 일을 시키기 위한 인터페이스를 설계하고 검증하는 작업이다.**

---

# 0. 왜 이번 주에 Prompting을 다루는가

지난주에는 아래를 중심으로 봤습니다.

- LLM은 결국 **입력 context를 보고 다음 출력을 계산하는 모델**
- runtime / host app이 **실행, 상태 관리, tool integration**을 담당
- 따라서 **무엇을 context로 넣느냐**가 agent 품질을 좌우함

이번 주에는 그 연장선에서,  
**context를 가장 직접적으로 설계하는 앞단 인터페이스인 prompting**을 다룹니다.

즉 이번 주는 “프롬프트 잘 쓰는 꿀팁”보다 아래 질문에 답하는 시간이 됩니다.

- 좋은 prompt는 구조적으로 어떻게 생겼는가?
- 어떤 prompt가 왜 더 잘 작동하는가?
- prompting 연구는 어떤 문제를 해결하려고 발전했는가?
- “좋아 보이는 prompt”를 넘어서, 더 나은 prompt인지 어떻게 검증할 수 있는가?
- 왜 결국 prompting만으로는 부족해서 SFT / RLHF / DPO 같은 학습 레이어가 등장했는가?

---

# 1. 이번 주 학습 목표

## 반드시 가져가야 하는 것
1. **좋은 prompt와 나쁜 prompt의 차이**를 실제 예시로 설명할 수 있다.
2. **System / Developer / User / Context / Example / Output Contract** 같은 프롬프트 레이어를 구분할 수 있다.
3. 모델이 prompt를 실제로는 **최종 token sequence**로 본다는 감각을 가진다.
4. **Jinja2 같은 템플릿 엔진**을 왜 쓰는지 설명할 수 있다.
5. **CoT / ReAct / Self-Consistency / Least-to-Most** 같은 연구 흐름이 왜 나왔는지 안다.
6. 논문에서 prompting을 어떻게 **benchmark / eval** 했는지 읽을 수 있다.
7. 작은 **prompt harness**를 만들어 Prompt A/B를 비교할 수 있다.
8. prompting의 한계를 이해하고, 왜 **SFT / RLHF / DPO / Constitutional AI**로 이어지는지 설명할 수 있다.

---

# 2. 이번 주 강의 흐름

## Chapter 0. 지난주 recap: “모든 건 context”
- LLM은 결국 context를 보고 다음 출력을 계산한다.
- prompting은 그 context를 가장 직접적으로 설계하는 레이어다.
- 좋은 prompting = 좋은 context engineering의 시작점

## Chapter 1. 좋은 prompt / 나쁜 prompt 비교
- 같은 task를 가지고 prompt만 바꿨을 때 결과가 어떻게 달라지는지 확인
- 애매한 지시 / 형식 없음 / 제약 없음 / 예시 없음 → 실패 사례 보기
- 명확한 instruction / context / format / done criteria → 개선 사례 보기

---

### 왜 이 장이 먼저 필요한가
- 모두가 "프롬프트가 중요하다"는 말은 안다. 하지만 agent 개발에서는 그 말을 **비용, latency, eval, safety를 포함한 설계 문제**로 다시 읽어야 한다.
- production에서는 frontier model을 항상 쓸 수 없기 때문에, **상대적으로 작은 모델에서 원하는 동작을 최대한 안정적으로 끌어내는 prompt 설계**가 중요하다. Artificial Analysis의 **2025 Year-End Edition 본문 p.12 / PDF 10쪽**은 reasoning model의 `~10x tokens/query`, agent의 `~20x requests/use`를 제시하고, **Q3 2025 본문 p.35 / PDF 15쪽**은 비추론 `~14M` 대 추론 `~77M` output tokens를 보여준다.
- 같은 Year-End 보고서의 **본문 p.20 / PDF 18쪽** deep dive는 한 걸음 더 나아가, **more output tokens doesn’t translate to higher intelligence**이며 agent 문맥에서는 **using various tools effectively**가 더 중요하다고 설명한다.
- agent 실패를 "모델이 멍청해서"로 뭉개면 안 된다. 실제로는 **모델 성능 / prompt contract / tool wiring / eval 설계**를 분리해서 봐야 한다.
- 여기서 말하는 "tool을 잘 쓴다"는 것도 결국 prompt 문제다. tool description, tool-use rule, output contract 같은 instruction이 모델 행동을 바꾼다. 그래도 안정화가 안 되면 그 다음에 SFT / RLHF / tool-use fine-tuning 이야기가 나온다.
- prompt는 기능 제어 수단이면서 동시에 공격 표면이기도 하다. prompt injection, system prompt leakage, tool poisoning 같은 문제가 여기서 바로 연결된다.

### Chapter 1 mini lab preview
- 같은 user request를 두고 **internal prompt만 바꿔서** 결과를 비교한다.
- 비교 항목은 정확성만이 아니라 **형식 준수, 누락, 환각, tool-use honesty, 비용/latency**까지 본다.
- 이 실습의 목적은 "좋은 prompt는 길다"를 보여주는 것이 아니라, **좋은 prompt는 역할, 제약, tool usage rule, 산출 형식, 검증 기준이 구조화되어 있다**는 점을 체감하게 하는 것이다.

### 케이스 스터디: 네이버 AI 쇼핑 가이드 시연
- 네이버 공식 설명에 따르면 `AI 쇼핑 가이드`는 **쇼핑 이력과 관심사를 반영한 개인 맞춤형 상품 추천**에 초점이 있다.
- 따라서 짧은 탐색형 요청에는 잘 맞지만, **브랜드별 대량 수집 + 통계 + 비교 분석** 같은 긴 workflow 요청은 다른 문제로 바뀐다. 이 해석은 수업용 inference다.
- 이 시연의 포인트는 "서비스가 멍청하다"가 아니라, **실서비스는 비용과 latency 제약 때문에 모든 요청을 무제한 고성능 agent로 처리할 수 없고, 그래서 prompt / workflow 설계가 중요하다**는 점을 보여주는 것이다.

짧은 요청:
```text
32인치 QHD 모니터 추천해줘. 사무용이랑 영상 시청용으로 쓸 거고, 가성비 좋은 모델 위주로 보고 싶어.
```

긴 요청:
```text
나는 32인치 QHD 모니터를 찾고 있어. 한성, LG, 삼성, 알파스캔, 델, 필립스, 뉴싱크 같은 브랜드를 대상으로 각각 검색해서 가격이 낮은 순서부터 높은 순서까지 20개씩 정리해 줘. 그 다음 각 브랜드별 평균 가격, 최소값, 최대값을 계산하고, 주사율/패널 종류/밝기/HDR 지원/스피커 유무/베사홀/AS 특징 같은 스펙을 비교하는 표를 만들어 줘. 마지막에는 이 데이터를 바탕으로 진짜 가성비가 좋은 모델을 3개 추천하고, 왜 그 모델이 가격 대비 괜찮은지 분석해서 설명해 줘.
```

### 실습용 모델 방향
- 기본 후보는 **작고 반복 실험이 쉬운 open model**로 잡는 것이 좋다.
- 첫 번째 노트북 실습은 `qwen/qwen3-8b`로 가도 된다. reasoning / non-thinking을 오갈 수 있는 계열이라 도구 사용 instruction에 따라 행동 차이가 더 눈에 띌 수 있다.
- 예를 들어 `google/gemma-3-12b-it` 같은 모델은 수업에서 여러 번 돌려 보기 좋고, 같은 모델에 prompt만 바꿨을 때 차이를 보여주기에도 깔끔하다.
- benchmark 점수는 모델 후보를 고르는 참고자료일 뿐이며, 실제 판단은 Chapter 8의 작은 harness / eval로 이어져야 한다.

## Chapter 2. Prompt의 구조와 종류
- System / Developer prompt
- User prompt
- Context prompt
- Example / Few-shot prompt
- Output contract
- Self-check / critique prompt
- Tool description / tool-use instruction / host rule

## Chapter 3. 모델은 prompt를 실제로 어떻게 보는가
- role/message 구조
- chat template
- 최종 token sequence
- 왜 control tokens / formatting / delimiters가 중요한가

## Chapter 4. Prompt templating
- txt / md 파일
- inline hardcoded string
- Jinja2 template
- 왜 템플릿 엔진을 쓰는가
- 반복, 조건문, 예시 loop, output_format switch 같은 것이 왜 중요한가

## Chapter 5. Prompt caching
- static prefix vs dynamic suffix
- instructions / examples를 앞에 두는 이유
- cache hit에 유리한 구조
- prompt 구조가 품질뿐 아니라 비용과 latency에도 영향을 준다는 점

## Chapter 6. Prompting의 역사
- Zero-shot / Few-shot
- Chain-of-Thought (CoT)
- Self-Consistency
- Least-to-Most
- Plan-and-Solve
- Program-of-Thoughts
- ReAct
- Tree of Thoughts
- Self-Refine

## Chapter 7. 논문들은 어떻게 좋은 prompt를 판단했는가
- baseline
- benchmark
- metric
- prompt pattern
- ablation / 비교 방식

## Chapter 8. Prompt harness engineering 한 스푼
- dataset
- rubric / grader
- experiment
- failure log
- “이 prompt가 더 좋아 보인다”가 아니라, 어떻게 검증할 수 있는가

## Chapter 9. Prompting의 한계와 학습 레이어
- SFT
- RLHF
- DPO
- Constitutional AI
- prompting만으로 해결되지 않는 선호 / 스타일 / 거절 정책 / 안전 문제

---

# 3. 프롬프트의 구조: 가장 먼저 볼 것

프롬프트를 아래 5개 블록으로 보면 이해가 쉽습니다.

1. **Instruction**  
   무엇을 하라는가

2. **Context**  
   어떤 배경정보를 참고해야 하는가

3. **Constraint**  
   무엇을 하면 안 되는가 / 어떤 제약이 있는가

4. **Output Contract**  
   어떤 형식으로 결과를 내야 하는가

5. **Done Definition**  
   무엇을 만족하면 “완료”라고 볼 것인가

이 구조를 먼저 잡고 나면, CoT나 ReAct도 “기법 이름”이 아니라  
**이 블록들을 어떻게 더 잘 설계하고 조합할 것인가**로 이해할 수 있습니다.

---

# 4. Prompt의 종류와 control layer

## 4-1. Prompt layer 구분
- **System / Developer prompt**: 모델의 상위 행동 규칙, 우선순위, 정책, 역할
- **User prompt**: 사용자가 현재 요청하는 작업
- **Context prompt**: 문서, 검색 결과, 메모리, retrieved chunk 등
- **Example / Few-shot prompt**: 원하는 형식과 판단 기준을 보여주는 예시
- **Output contract**: JSON, Markdown, 표, 섹션 구조 같은 출력 형식
- **Self-check / critique prompt**: 마지막에 스스로 검토하게 하는 블록

## 4-2. 왜 구분이 중요한가
프롬프트를 하나의 큰 문장으로만 보면:
- 어디가 instruction인지
- 어디가 context인지
- 어디가 output 형식인지
- 어디가 safety / policy인지
를 분리하기 어려워집니다.

프롬프트를 레이어로 나누면:
- 유지보수
- 실험
- A/B 테스트
- caching
- template rendering
이 훨씬 쉬워집니다.

---

# 5. 모델은 prompt를 실제로 어떻게 보는가

사람 입장에서는:
- system message
- user message
- examples
- tool definitions
처럼 분리해서 보지만,

모델 입장에서는 결국 이 모든 것이  
**template를 거쳐 직렬화된 하나의 최종 입력 시퀀스**로 들어갑니다.

즉,
- role
- delimiters
- control tokens
- chat template
- tool definitions
- examples
- context blocks
전부 다 최종적으로는 token sequence의 일부가 됩니다.

이 관점이 중요합니다.  
그래야 왜 “모든 건 context”인지,  
왜 formatting과 delimiter가 중요한지 자연스럽게 연결됩니다.

---

# 6. Jinja2 같은 템플릿 엔진은 왜 필요한가

## 6-1. txt / md 파일의 장점
- 정적인 system prompt 저장에 좋음
- 읽기 쉽고 Git diff가 깔끔함
- 노션/문서와 연결하기 쉬움

## 6-2. inline hardcoded string의 장점
- 가장 빠르게 데모 가능
- one-off 실험에 적합

## 6-3. 하지만 한계도 있음
- 변수 치환이 많아지면 지저분해짐
- 조건 분기 넣기 어려움
- few-shot examples 반복 삽입이 불편함
- prompt를 재사용/버전관리/실험하기 어려움

## 6-4. Jinja2를 쓰는 이유
Jinja2는 텍스트 템플릿 엔진입니다.  
변수, 조건문, 반복문을 써서 프롬프트를 렌더링할 수 있습니다.

예:
- examples가 있으면 examples block 삽입
- context가 비어 있으면 context block 생략
- output_format이 json이면 JSON contract 출력
- constraints를 list로 받아서 자동 렌더링

즉 Jinja2는 프롬프트를 “문장”이 아니라 **소프트웨어 자산**으로 관리하게 해줍니다.

## 6-5. 아주 간단한 예시
```python
from jinja2 import Template

template = Template("""
<system>
You are a careful analyst.
Return output in {{ output_format }}.
{% if constraints %}
Constraints:
{% for c in constraints %}
- {{ c }}
{% endfor %}
{% endif %}
</system>

{% if examples %}
<examples>
{% for ex in examples %}
Input: {{ ex.input }}
Output: {{ ex.output }}
{% endfor %}
</examples>
{% endif %}

<context>
{{ context }}
</context>

<task>
{{ user_query }}
</task>
""")

prompt = template.render(
    output_format="markdown",
    constraints=["Do not hallucinate", "Cite uncertainty clearly"],
    examples=[
        {"input": "회의록 요약", "output": "핵심 요약 + action items"}
    ],
    context="이번 회의는 기능 스코프 확정 논의였다.",
    user_query="회의 내용을 5줄로 요약해줘"
)
```

---

# 7. Prompt caching: 왜 구조가 비용에도 영향을 주는가

## 핵심 아이디어
cache hit는 보통 **같은 prefix가 반복될 때** 발생합니다.

그래서:
- system instructions
- examples
- long static context
- output contract
같은 **반복되는 내용은 앞쪽에 두고**

- user-specific input
- per-request context
- dynamic variables
같은 **변하는 내용은 뒤쪽에 두는 편**이 유리합니다.

즉 prompt 구조는 품질뿐 아니라:
- latency
- cost
- 운영 효율
에도 직접 영향을 줍니다.

---

# 8. Prompting의 역사: 왜 이런 방법론들이 나왔는가

## Zero-shot / Few-shot
- 제일 기본적인 prompting
- 모델에게 형식과 스타일, 판단 기준을 보여줌

## Chain-of-Thought (CoT)
- intermediate reasoning step을 드러내면 어려운 reasoning task에서 성능이 좋아짐
- arithmetic / commonsense / symbolic reasoning에서 큰 효과

## Self-Consistency
- CoT를 한 번만 뽑지 않고 여러 reasoning path를 샘플링해 가장 일관된 답을 고름

## Least-to-Most
- 어려운 문제를 더 작은 문제로 분해한 뒤 순차적으로 푸는 방식

## Plan-and-Solve
- 먼저 계획을 세우고, 그 계획에 따라 문제를 푸는 zero-shot prompting

## Program-of-Thoughts
- reasoning과 computation을 분리해서, 계산은 프로그램 실행에 맡김

## ReAct
- reasoning과 action을 interleave
- reasoning만으로는 부족하고, 환경과 상호작용하면서 정보를 모으게 함

## Tree of Thoughts
- 단일 reasoning path가 아니라 여러 thought path를 탐색하는 방식

## Self-Refine
- 초안 → 자기 피드백 → 수정의 루프

## 이 챕터의 핵심 메시지
이 기법들은 오래된 “팁”이 아니라,  
**reasoning과 action 문제를 prompting만으로 어떻게 다뤄볼 수 있을지에 대한 연구 흐름**입니다.

단, 최신 reasoning model에서는 explicit CoT 유도가 항상 도움이 되는 것은 아닙니다.  
왜 그런 기법이 나왔는지를 이해한 뒤, 모델 특성에 맞게 적용해야 합니다.

---

# 9. 논문은 어떻게 “좋은 prompt”를 판단했나

논문을 볼 때 아래 5가지를 확인하면 좋습니다.

1. **문제 정의**  
   기존 방식의 한계가 뭐였나

2. **핵심 아이디어**  
   어떤 prompting pattern을 새로 제안했나

3. **비교 기준(baseline)**  
   무엇과 비교했나

4. **benchmark / metric**  
   어떤 데이터셋, 어떤 평가 지표를 썼나

5. **결과 해석**  
   어느 구간에서 개선이 컸고, 한계는 뭐였나

---

# 10. Prompt harness engineering 한 스푼

이번 주에는 깊게 가지 않고, 아주 실전적으로만 봅니다.

## Prompt harness의 최소 구성
- **Dataset**: 어떤 입력 묶음으로 테스트할 것인가
- **Rubric / Grader**: 무엇을 잘했다고 볼 것인가
- **Experiment**: Prompt A / Prompt B를 같은 입력에 돌려 비교
- **Failure log**: 실패 사례를 모아 다음 수정으로 연결

## 핵심 문장
> Prompt engineering은 좋은 문장을 쓰는 일이고,  
> harness engineering은 그 문장이 실제로 더 좋은지 검증하는 일이다.

---

# 11. Prompting의 한계와 학습 레이어

## 11-1. 왜 prompting만으로는 부족한가
프롬프트만으로는:
- 일관된 스타일 유지
- 장기적 선호 정렬
- 안전한 거절 패턴
- 유해한 요청에 대한 반응
- 사용자의 선호에 맞는 전역 행동
같은 부분을 완전히 통제하기 어렵습니다.

## 11-2. 그래서 등장한 것들
- **SFT (Supervised Fine-Tuning)**  
  사람이 쓴 demonstration으로 모델을 instruction-following하게 맞춤

- **RLHF**  
  사람이 두 응답을 비교/ranking → reward model → RL로 policy 업데이트

- **DPO**  
  reward model + RLHF 파이프라인을 단순화하여 직접 preference optimization

- **Constitutional AI / RLAIF**  
  인간 선호 외에 rule/principle과 AI feedback을 활용

## 이 챕터의 핵심 메시지
> prompting은 inference-time 제어고,  
> RLHF / DPO / Constitutional AI는 training-time 정렬이다.

---

# 12. Lab 설계

## Lab 1. 같은 task, 다른 prompt
### 목표
prompt가 실제 결과를 바꾼다는 것을 체감

### 방식
같은 task에 대해:
- bad prompt
- improved prompt
- few-shot prompt
- self-check prompt
를 비교

### 체크할 것
- 정확성
- 형식 준수
- 환각 여부
- 누락 여부

---

## Lab 2. Jinja2로 prompt 자산화하기
### 목표
프롬프트를 문자열이 아니라 “템플릿 자산”으로 관리하는 감각 익히기

### 방식
- inline hardcoded string 버전
- txt / md 파일 버전
- jinja2 템플릿 버전
을 각각 만들어 비교

### 산출물 예시
- `prompts/base_prompt.j2`
- `examples.json`
- `render_prompt.py`

---

## Lab 3. caching-friendly prompt 구조 만들기
### 목표
정적 prefix와 동적 suffix를 분리하는 구조 연습

### 방식
- instructions / examples / contract를 앞쪽에 두기
- user-specific variables는 뒤쪽에 두기
- 어떤 구조가 cache hit에 유리한지 설명

---

## Lab 4. mini prompt harness
### 목표
좋아 보이는 prompt를 넘어서, 비교 가능한 prompt 실험 만들기

### 방식
- 10~20개 입력으로 작은 eval set 만들기
- rubric 3개 정의: 정확성 / 형식 준수 / 환각 여부
- Prompt A vs B 비교
- 실패 사례 3개 골라 revision note 작성

---

# 13. 참고자료 패키지

## A. 공식 documentation / guide

### OpenAI
- Prompt engineering guide  
  https://developers.openai.com/api/docs/guides/prompt-engineering/

- Prompt guidance for GPT-5.4  
  https://developers.openai.com/api/docs/guides/prompt-guidance/

- Prompting overview  
  https://developers.openai.com/api/docs/guides/prompting/

- Prompt caching  
  https://developers.openai.com/api/docs/guides/prompt-caching/

- Reasoning best practices  
  https://developers.openai.com/api/docs/guides/reasoning-best-practices/

- Working with evals  
  https://developers.openai.com/api/docs/guides/evals/

- Testing Agent Skills Systematically with Evals  
  https://developers.openai.com/blog/eval-skills

- GPT-4.1 Prompting Guide  
  https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide/

- Codex Prompting Guide  
  https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide/

### Anthropic / Claude
- Prompting best practices  
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

- Effective context engineering for AI agents  
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

- Prompt caching  
  https://platform.claude.com/docs/en/build-with-claude/prompt-caching

- Claude Messages API (system parameter 포함)  
  https://platform.claude.com/docs/en/api/messages/create

- Build with Claude / learning hub  
  https://www.anthropic.com/learn/build-with-claude

### Google / Gemini
- Prompt design strategies  
  https://ai.google.dev/gemini-api/docs/prompting-strategies

- Use system instructions  
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/system-instructions

- Context caching  
  https://ai.google.dev/gemini-api/docs/caching

- Gemini 3 thinking / developer guide  
  https://ai.google.dev/gemini-api/docs/gemini-3

---

## B. Prompt templating / serialization / rendering

- Jinja docs  
  https://jinja.palletsprojects.com/en/stable/

- Jinja template designer docs  
  https://jinja.palletsprojects.com/en/stable/templates/

- Hugging Face chat templating  
  https://huggingface.co/docs/transformers/en/chat_templating

- Writing a chat template  
  https://huggingface.co/docs/transformers/en/chat_templating_writing

- OpenAI Harmony article  
  https://developers.openai.com/cookbook/articles/openai-harmony/

---

## C. 논문 (핵심 papers)

### Prompting / reasoning
- Chain-of-Thought Prompting Elicits Reasoning in Large Language Models  
  https://arxiv.org/abs/2201.11903

- Self-Consistency Improves Chain of Thought Reasoning in Language Models  
  https://arxiv.org/abs/2203.11171

- Least-to-Most Prompting Enables Complex Reasoning in Large Language Models  
  https://arxiv.org/abs/2205.10625

- Plan-and-Solve Prompting  
  https://arxiv.org/abs/2305.04091

- Program of Thoughts Prompting  
  https://arxiv.org/abs/2211.12588

- ReAct: Synergizing Reasoning and Acting in Language Models  
  https://arxiv.org/abs/2210.03629

- Tree of Thoughts  
  https://arxiv.org/abs/2305.10601

- Self-Refine  
  https://arxiv.org/abs/2303.17651

### Alignment / learning layer
- Training language models to follow instructions with human feedback (InstructGPT)  
  https://arxiv.org/abs/2203.02155

- Direct Preference Optimization (DPO)  
  https://arxiv.org/abs/2305.18290

- Constitutional AI  
  https://arxiv.org/abs/2212.08073

---

## D. Source / repos

- Anthropic Interactive Prompt Engineering Tutorial  
  https://github.com/anthropics/prompt-eng-interactive-tutorial

- Anthropic courses repo  
  https://github.com/anthropics/courses

- OpenAI evals  
  https://github.com/openai/evals

- ReAct prompting code  
  https://github.com/ysymyth/ReAct

- Hugging Face Transformers  
  https://github.com/huggingface/transformers

- Jinja source repo  
  https://github.com/pallets/jinja

---

## E. Video / course references

### YouTube / recorded talks
- Prompting 101 | Code w/ Claude  
  https://www.youtube.com/watch?v=ysPbXH0LpIE

- Prompting for Agents | Code w/ Claude  
  https://www.youtube.com/watch?v=XSZP9GhhuAc

- OpenAI Prompt Engineering  
  https://www.youtube.com/watch?v=L1h2OdeDKfo

### Course / tutorial
- ChatGPT Prompt Engineering for Developers (DeepLearning.AI × OpenAI)  
  https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/

- Anthropic interactive tutorial repo (실습형)  
  https://github.com/anthropics/prompt-eng-interactive-tutorial

---

# 14. 추천 읽기 순서

## 수업 전 가볍게
1. OpenAI Prompt engineering guide
2. Claude Prompting best practices
3. Gemini Prompt design strategies

## 수업 중 / 직후
1. Jinja docs + HF chat templating
2. CoT / ReAct / InstructGPT 논문 초록
3. Prompt caching docs
4. Evals / harness docs

## 심화
1. Self-Consistency
2. Least-to-Most
3. DPO
4. Constitutional AI

---

# 15. 이번 주 수업에서 가져가야 하는 3문장

1. **프롬프트는 모델에게 말을 잘 거는 기술이 아니라, context를 설계하는 인터페이스다.**
2. **좋은 프롬프트는 구조화되고, 템플릿화되고, 검증 가능해야 한다.**
3. **prompting은 중요하지만, prompting만으로 다 안 되기 때문에 eval / RLHF / DPO 같은 다음 레이어가 등장했다.**
