# Lab 2 PRD
## 프레임워크 없이 최소 Tool Calling Runtime 직접 만들기

---

## 1. 목적
이번 랩의 목적은 **framework abstraction을 걷어내고 공통 패턴을 직접 보는 것**이다.

참가자가 이 랩을 끝내면 아래를 이해해야 한다.

- tool calling은 마법이 아니라 loop다
- model output parsing, validation, dispatch, execution, result injection이 분리된 단계다
- framework는 이 반복 구조를 감싸는 편의 abstraction이다

---

## 2. 이번 랩에서 만들 것
프레임워크 없이 아주 얇은 Python 코드로 다음을 구현한다.

- tool schema 정의
- tool registry
- OpenRouter live model call wrapper
- tool call parsing
- validation
- execution
- tool result를 message history에 다시 넣기
- final answer가 나올 때까지 반복

---

## 3. 비목표
이번 랩에서는 아래는 최소화한다.

- 완전한 production parser
- robust JSON error recovery
- tracing / telemetry
- async execution
- multi-tool concurrency
- MCP 연결
- framework/SDK 기반 agent runtime

이 랩의 목적은 **구조 드러내기**다.

---

## 4. 데모 시나리오
1. `add`, `search_docs` 같은 단순 tool을 준비한다
2. messages/history 초기값을 만든다
3. `call_model(...)`에서 OpenRouter chat completions endpoint로 tool specs를 같이 보낸다
4. model output이 tool call이면 parse한다
5. schema validate 후 함수 실행
6. result를 tool message로 넣고 다시 model 호출
7. final answer가 나오면 종료

---

## 5. 핵심 학습 포인트
- model과 executor가 다르다
- tool schema는 contract다
- result는 반드시 history/context로 다시 들어간다
- memory/history를 잘못 자르면 tool loop가 깨질 수 있다

---

## 6. 구현 범위
### 포함
- single-turn + multi-step tool loop
- 1~2개 tool
- 간단한 JSON schema validation
- tool result injection

### 제외
- retries/fallback 고도화
- approval gate
- sandbox
- MCP transport

---

## 7. 산출 코드 구성안
단일 파일 또는 2파일 정도로 충분하다.

### 예시 파일
- `minimal_runtime.py`
- `tools.py` (선택)

### 주요 함수
- `build_tool_specs()`
- `call_model(messages, tools)`
- `parse_tool_call(response)`
- `validate_args(args, schema)`
- `dispatch_tool(name, args)`
- `inject_tool_result(messages, name, result)`

---

## 8. 시연 포인트
### 시연 A
정상 동작
- “7+5 계산해줘” → add tool 사용 → final answer

### 시연 B
schema/args mismatch
- required field 누락
- type mismatch
- validation error 발생

### 시연 C
tool description 변경
- 설명을 애매하게 만들면 잘못 선택하거나 안 쓰는 장면

---

## 9. 성공 기준
- 참가자가 loop 전체를 눈으로 따라갈 수 있다
- “framework가 사실상 이 구조를 감싸는 거구나”를 이해한다
- chapter 2 다이어그램과 실제 코드가 연결된다

---

## 10. 발표/수업 운영 팁
- 코드 길이는 짧을수록 좋다
- 함수 이름을 너무 세련되게 짓기보다 구조가 드러나게 짓는다
- 각 단계마다 print/log를 넣어 흐름을 보이게 한다
- response raw / parsed / executed / reinjected 를 분리해서 출력하면 좋다

---

## 11. 후속 연결
이 랩이 끝나면 다음 질문으로 넘어간다.

> “좋아, 직접 구현해보니 결국 loop라는 건 알겠어.
> 그러면 MCP는 이 loop 어디에 들어가고, tool calling과 뭐가 다른 거지?”

그 질문이 Chapter 3 / Lab 3으로 이어진다.
