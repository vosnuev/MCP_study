# Week 5 Ch5. Coding Agent CLI Context and MCP Registration

## 한 줄 핵심

Coding agent는 단순한 프롬프트 앱이 아니라, **instructions + tools + permissions + sandbox + MCP client**를 묶은 runtime system이다.

## 이 챕터에서 정리할 것

- config file location
- project/user/global instruction layering
- permission / approval rule
- sandbox boundary
- built-in tool registry
- MCP server registration
- discovered MCP tools의 노출 방식
- 결과적으로 model에게 어떤 context bundle이 전달되는가

## 우선 관찰 대상

- Codex
- Claude Code
- OpenCode
- Goose
- Cline

## 읽을 때 던질 질문

1. instructions 파일은 어디서 읽는가?
2. permission은 tool 수준인가 command 수준인가?
3. MCP tools는 built-in tool과 같은 레이어로 합쳐지는가?
4. config가 context engineering에 어떤 영향을 주는가?
