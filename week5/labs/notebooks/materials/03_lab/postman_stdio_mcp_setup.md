# Postman STDIO MCP Server Setup

이 문서는 `week5/assignment/template`의 Python stdio MCP server를 Postman에서 바로 테스트하기 위한 복사/붙여넣기용 메모입니다.

## 1. 현재 서버 검증 상태

아래 서버는 Python MCP SDK client로 실제 연결과 호출을 확인했습니다.

```json
{
  "server": {
    "name": "Study MCP Server",
    "version": "1.27.0",
    "transport": "stdio",
    "status": "verified"
  },
  "verified_at": "2026-04-27",
  "verified_with": "Python MCP SDK ClientSession over stdio"
}
```

## 2. Postman STDIO 서버 설정

Postman에서 새 MCP request를 만들고 communication method를 `STDIO`로 선택한 다음, JSON config를 붙여 넣을 수 있는 화면이면 아래 값을 사용합니다.

```json
{
  "mcpServers": {
    "study-mcp": {
      "command": "/Users/iwonbin/.local/bin/uv",
      "args": [
        "--directory",
        "/Users/iwonbin/workspace/Study/boot/group_studies/ai_agent_study/week5/assignment/template",
        "run",
        "study-mcp-server"
      ]
    }
  }
}
```

Postman UI가 command/args를 각각 입력하는 형태라면 아래 값을 사용합니다.

```json
{
  "name": "study-mcp",
  "command": "/Users/iwonbin/.local/bin/uv",
  "args": [
    "--directory",
    "/Users/iwonbin/workspace/Study/boot/group_studies/ai_agent_study/week5/assignment/template",
    "run",
    "study-mcp-server"
  ]
}
```

## 3. Postman에서 실제 MCP request 보내는 순서

Postman MCP request는 일반 HTTP request처럼 URL과 body를 직접 만들어서 보내는 방식이 아닙니다. 먼저 MCP server에 연결하고, Postman이 server capability를 읽어 온 다음, Tools / Resources / Prompts 탭에서 실행할 capability를 선택해서 보냅니다.

공식 흐름은 다음과 같습니다.

1. Postman에서 workspace `SKN_AI_AGENT_STUDY`를 엽니다.
2. 왼쪽 sidebar에서 `MCP`를 클릭해서 새 MCP request를 만듭니다.
3. communication method로 `STDIO`를 선택합니다.
4. 위의 server config JSON을 붙여 넣거나, command/args를 직접 입력합니다.
5. `Load Capabilities`를 클릭합니다.
6. macOS 권한/consent prompt가 나오면 허용합니다.
7. 연결이 성공하면 `Tools`, `Resources`, `Prompts` 탭에 서버 capability가 표시됩니다.
8. 실행할 capability를 선택하고 arguments를 입력합니다.
9. `Run`을 클릭합니다.
10. 결과는 `Response` 탭에서 확인합니다. 연결/실행 로그는 `Notifications` 탭에서도 볼 수 있습니다.

즉 아래의 JSON들은 HTTP body가 아니라, Postman MCP 화면에서 capability를 선택한 뒤 arguments 칸에 넣는 값입니다.

참고 문서:

- https://learning.postman.com/docs/postman-ai/mcp-requests/create
- https://learning.postman.com/docs/postman-ai/mcp-requests/interact

다른 컴퓨터나 다른 clone 위치에서는 `args[1]`을 본인 환경의 `week5/assignment/template` 절대 경로로 바꿉니다.

```json
{
  "mcpServers": {
    "study-mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "/ABSOLUTE/PATH/TO/ai_agent_study/week5/assignment/template",
        "run",
        "study-mcp-server"
      ]
    }
  }
}
```

## 4. Server capability

Postman에서 `Load Methods` 또는 capability discovery를 수행한 뒤 아래 항목이 보이면 서버 연결은 정상입니다.

```json
{
  "tools": [
    {
      "name": "get_week_outline",
      "description": "Get the outline for one study week.",
      "input": {
        "week": "integer"
      }
    },
    {
      "name": "search_study_topics",
      "description": "Find study weeks whose outline contains the query string.",
      "input": {
        "query": "string"
      }
    }
  ],
  "resources": [
    {
      "uri": "study://weeks",
      "description": "List available study weeks."
    }
  ],
  "resource_templates": [
    {
      "uri_template": "study://week/{week}",
      "description": "Return a short overview for a given study week."
    }
  ],
  "prompts": [
    {
      "name": "weekly_recap",
      "title": "Weekly Recap",
      "description": "Create a prompt for writing a weekly study recap.",
      "arguments": {
        "week": "integer",
        "audience": "string, optional"
      }
    }
  ]
}
```

## 5. Tool request 보내기

Postman에서 `Tools` 탭을 열고 tool 이름을 클릭합니다. Postman이 JSON Message를 만들어 주면 arguments 부분에 아래 값을 넣고 `Run`을 누릅니다.

### get_week_outline

Postman UI에서 선택할 capability:

```json
{
  "tab": "Tools",
  "capability": "get_week_outline"
}
```

arguments:

```json
{
  "week": 5
}
```

예상 응답:

```json
{
  "week": 5,
  "outline": "Tool runtime internals, frameworks, MCP, coding agents"
}
```

### search_study_topics

Postman UI에서 선택할 capability:

```json
{
  "tab": "Tools",
  "capability": "search_study_topics"
}
```

arguments:

```json
{
  "query": "MCP"
}
```

예상 응답:

```json
{
  "query": "MCP",
  "matches": [
    {
      "week": 2,
      "outline": "Tool use, MCP, skill, runtime boundary"
    },
    {
      "week": 5,
      "outline": "Tool runtime internals, frameworks, MCP, coding agents"
    }
  ]
}
```

## 6. Resource request 보내기

Postman에서 `Resources` 탭을 열고 resource를 선택합니다. resource는 tool처럼 임의의 함수 인자를 넣는 것이 아니라 URI를 읽는 방식입니다.

### study://weeks

Postman UI에서 선택할 capability:

```json
{
  "tab": "Resources",
  "capability": "study://weeks"
}
```

resource URI:

```json
{
  "uri": "study://weeks"
}
```

예상 응답:

```json
{
  "weeks": [
    2,
    3,
    4,
    5
  ]
}
```

### study://week/{week}

Postman UI에서 선택할 capability:

```json
{
  "tab": "Resources",
  "capability": "study://week/{week}"
}
```

resource URI:

```json
{
  "uri": "study://week/5"
}
```

예상 응답:

```json
"Tool runtime internals, frameworks, MCP, coding agents"
```

## 7. Prompt request 보내기

Postman에서 `Prompts` 탭을 열고 prompt 이름을 클릭합니다. arguments를 입력하면 MCP server가 재사용 가능한 prompt message를 만들어 반환합니다.

### weekly_recap

Postman UI에서 선택할 capability:

```json
{
  "tab": "Prompts",
  "capability": "weekly_recap"
}
```

arguments:

```json
{
  "week": "5",
  "audience": "Postman test"
}
```

예상 응답:

```json
{
  "messages": [
    {
      "role": "user",
      "content": {
        "type": "text",
        "text": "Write a concise Week 5 recap for Postman test.\nUse this outline as grounding: Tool runtime internals, frameworks, MCP, coding agents\nInclude key concepts, one practical example, and one follow-up question."
      }
    }
  ]
}
```

## 8. 한번에 확인할 테스트 순서

수업 중에 빠르게 데모할 때는 아래 순서로만 확인하면 충분합니다.

```json
[
  {
    "step": 1,
    "postman_action": "Create MCP request",
    "input": "STDIO server config JSON 붙여넣기"
  },
  {
    "step": 2,
    "postman_action": "Load Capabilities",
    "expected": ["Tools", "Resources", "Prompts"]
  },
  {
    "step": 3,
    "postman_action": "Tools > get_week_outline > Run",
    "arguments": {
      "week": 5
    }
  },
  {
    "step": 4,
    "postman_action": "Resources > study://weeks > Run",
    "arguments": {
      "uri": "study://weeks"
    }
  },
  {
    "step": 5,
    "postman_action": "Prompts > weekly_recap > Run",
    "arguments": {
      "week": "5",
      "audience": "Postman test"
    }
  }
]
```

## 9. Inspector 비교 명령

Postman에서 연결이 안 되면 같은 server command를 Inspector에서 먼저 확인합니다.

```bash
npx -y @modelcontextprotocol/inspector /Users/iwonbin/.local/bin/uv --directory /Users/iwonbin/workspace/Study/boot/group_studies/ai_agent_study/week5/assignment/template run study-mcp-server
```

Inspector에서 capability가 보이면 MCP server 자체는 정상이고, Postman 쪽 STDIO 설정 입력 형태를 다시 확인하면 됩니다.

## 10. Postman collection 정보

Postman workspace `SKN_AI_AGENT_STUDY`에 안내용 collection을 만들어 두었습니다.

```json
{
  "workspace": {
    "name": "SKN_AI_AGENT_STUDY",
    "id": "15631f0a-734f-4df3-b9c3-8ed9c4d30549"
  },
  "collection": {
    "name": "Week 5 Lab 3 - Study MCP Server Test",
    "uid": "38040299-7e0a6f33-245b-4d2a-a6fe-c0910179d9ce"
  }
}
```
