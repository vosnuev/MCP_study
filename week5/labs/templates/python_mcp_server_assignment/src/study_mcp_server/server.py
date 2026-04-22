from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Study MCP Server", json_response=True)

WEEK_OUTLINES = {
    2: "Tool use, MCP, skill, runtime boundary",
    3: "Prompt engineering, templating, caching, eval",
    4: "RAG, GraphRAG, memory layer, context engineering",
    5: "Tool runtime internals, frameworks, MCP, coding agents",
}


@mcp.resource("study://weeks")
def list_weeks() -> dict[str, list[int]]:
    """List available study weeks."""
    return {"weeks": sorted(WEEK_OUTLINES)}


@mcp.resource("study://week/{week}")
def get_week_resource(week: int) -> str:
    """Return a short overview for a given study week."""
    return WEEK_OUTLINES.get(week, f"Week {week} outline is not defined yet.")


@mcp.tool()
def get_week_outline(week: int) -> dict[str, str | int]:
    """Get the outline for one study week."""
    return {
        "week": week,
        "outline": WEEK_OUTLINES.get(week, "No outline registered."),
    }


@mcp.tool()
def search_study_topics(query: str) -> dict[str, list[str]]:
    """Find weeks whose outline contains the query string."""
    needle = query.strip().lower()
    matches = [
        f"week{week}: {outline}"
        for week, outline in WEEK_OUTLINES.items()
        if needle and needle in outline.lower()
    ]
    return {"query": query, "matches": matches}


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
