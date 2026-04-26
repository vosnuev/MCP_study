from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from study_mcp_server.study_logic import (
    build_weekly_recap_prompt,
    get_week_outline_text,
    list_available_weeks,
    search_topic_matches,
)

# 이 파일은 "MCP 서버 선언 레이어" 예시입니다.
# 실제 검색/계산/파일 읽기 같은 비즈니스 로직은 study_logic.py에 두고,
# main.py에서는 그 함수를 MCP tool/resource/prompt로 노출하는 선언만 담당합니다.
#
# FastMCP는 Model Context Protocol 공식 Python SDK(mcp[cli])가 제공하는
# high-level API입니다. 낮은 수준의 JSON-RPC 메시지를 직접 다루지 않고,
# decorator로 tool/resource/prompt를 등록할 수 있게 해 주는 편의 레이어입니다.
# 고급 기능으로 completion, custom HTTP route, auth 설정도 다룰 수 있지만,
# 이번 과제에서는 tools/resources/prompts와 stdio 실행만 사용합니다.
#
# FastMCP 생성자에서 자주 보는 옵션:
# - name: Inspector나 client에 표시될 서버 이름
# - instructions: client/model에게 보여줄 서버 사용 설명
# - debug, log_level: 개발 중 로그 레벨 조정
# - host, port, sse_path, streamable_http_path: HTTP transport를 쓸 때의 서버 설정
# - json_response, stateless_http: HTTP 응답 방식과 상태 관리 방식
# - warn_on_duplicate_tools/resources/prompts: 중복 등록 경고
# - auth, transport_security: remote HTTP 서버로 운영할 때의 인증/보안 설정
#
# 이번 과제는 local coding agent에 붙이는 것이 목적이므로 stdio transport만 사용합니다.
mcp = FastMCP(
    "Study MCP Server",
    instructions=(
        "Study notes MCP server example. Use tools for actions, resources for "
        "readable context, and prompts for reusable prompt templates."
    ),
    log_level="INFO",
)


# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------
# Tool은 client/model이 "필요하면 호출할 수 있는 함수"입니다.
# 중요한 점은 LLM이 이 Python 함수를 직접 실행하는 것이 아니라는 것입니다.
# Agent framework나 coding agent product가 tool schema를 모델에게 보여주고,
# 모델이 tool call을 선택하면 client/runtime이 실제 함수를 호출합니다.
@mcp.tool()
def get_week_outline(week: int) -> dict[str, str | int]:
    """Get the outline for one study week."""
    return {
        "week": week,
        "outline": get_week_outline_text(week),
    }


@mcp.tool()
def search_study_topics(query: str) -> dict[str, list[dict[str, str | int]]]:
    """Find study weeks whose outline contains the query string."""
    return {
        "query": query,
        "matches": search_topic_matches(query),
    }


# ---------------------------------------------------------------------------
# Resources
# ---------------------------------------------------------------------------
# Resource는 URI로 읽을 수 있는 context입니다.
# Tool이 "행동/action"에 가깝다면, resource는 "읽을 수 있는 자료/context"에 가깝습니다.
# 아래의 "study://week/{week}"처럼 path parameter가 있는 URI는 resource template처럼
# 동작하며, Inspector나 client에서 discover한 뒤 특정 URI로 read할 수 있습니다.
@mcp.resource("study://weeks")
def list_weeks() -> dict[str, list[int]]:
    """List available study weeks."""
    return {"weeks": list_available_weeks()}


@mcp.resource("study://week/{week}")
def get_week_resource(week: int) -> str:
    """Return a short overview for a given study week."""
    return get_week_outline_text(week)


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------
# Prompt는 반복해서 쓸 수 있는 prompt template입니다.
# Client가 이 prompt를 목록으로 보여주거나, 인자를 넣어서 메시지 초안을 만들 수 있습니다.
# Tool/resource만 있는 서버보다 "이 서버를 어떻게 쓰면 좋은지"를 더 명확히 전달할 수 있습니다.
@mcp.prompt(title="Weekly Recap")
def weekly_recap(week: int, audience: str = "the study group") -> str:
    """Create a prompt for writing a weekly study recap."""
    return build_weekly_recap_prompt(week=week, audience=audience)


def main() -> None:
    """Run the MCP server over stdio for local agent clients."""
    # run()의 transport 옵션은 "stdio", "sse", "streamable-http"를 지원합니다.
    # 이번 과제에서는 Codex/Claude Code/Gemini CLI 같은 local coding agent가
    # subprocess로 서버를 띄우는 stdio 방식을 사용합니다.
    # remote server 실습을 할 때만 sse 또는 streamable-http를 검토하면 됩니다.
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
