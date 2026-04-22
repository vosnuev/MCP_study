# Week 5 Ch4. MCP Client/Server Lifecycle and Capabilities

## 한 줄 핵심

MCP는 model이 직접 쓰는 protocol이 아니라, **host 안의 MCP client가 external capability를 표준 방식으로 연결하기 위한 protocol**이다.

## 이 챕터에서 정리할 것

- host / MCP client / MCP server / external system 구분
- initialize
- protocol version negotiation
- capability negotiation
- tools/list
- tools/call
- resources
- prompts
- stdio vs remote transport

## 강조 포인트

- tools/list는 discovery다.
- tools/call은 invocation이다.
- resources는 읽기용 context surface다.
- tools는 action surface다.
- prompt는 reusable interaction surface다.

## 다음 챕터로의 연결

이제 실제 coding agent CLI가 MCP registration, permission, built-in tool merge를 어떻게 처리하는지 볼 수 있다.
