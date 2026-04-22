# Week 5 Overview: Context Engineering for Tool-Using Coding Agents

## 한 줄 핵심

이번 주는 prompting 팁이 아니라, **tool-using coding agent에서 context / tool contract / runtime / MCP가 어떻게 이어지는지**를 보는 회차다.

## 이번 주의 큰 구조

1. `Part 1`
   Week 2 recap -> context engineering -> tool schema / runtime loop -> framework 비교
2. `Part 2`
   MCP client / server / lifecycle / capability deep dive
3. `Part 3`
   coding agent CLI에서 config / permission / MCP registration / tool exposure가 어떻게 구현되는지 보기
4. `Practical`
   framework-free runtime lab + Python stdio MCP server assignment

## 왜 이 순서인가

- framework보다 먼저 일반 lifecycle을 잡아야 비교가 됩니다.
- MCP는 tool calling loop의 바깥이 아니라 그 loop에 연결되는 protocol layer로 봐야 합니다.
- coding agent CLI는 결국 `instructions + tools + permissions + runtime + MCP client`를 한 제품 안에서 묶은 사례입니다.

## 이번 주 참가자가 가져가야 할 문장

- LLM은 실행하지 않는다. 실행 요청을 표현한다.
- tool schema는 model/runtime/tool 사이의 contract다.
- tool calling은 schema -> model output -> parse -> validate -> execute -> observe loop다.
- prompting은 context engineering의 일부다.
- MCP는 host/client/server 사이의 protocol layer다.
- coding agent는 MCP client를 통해 external tools/resources를 붙인다.
