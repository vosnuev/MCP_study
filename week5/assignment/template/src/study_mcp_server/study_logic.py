from __future__ import annotations

WEEK_OUTLINES: dict[int, str] = {
    2: "Tool use, MCP, skill, runtime boundary",
    3: "Prompt engineering, templating, caching, eval",
    4: "RAG, GraphRAG, memory layer, context engineering",
    5: "Tool runtime internals, frameworks, MCP, coding agents",
}


def list_available_weeks() -> list[int]:
    return sorted(WEEK_OUTLINES)


def get_week_outline_text(week: int) -> str:
    return WEEK_OUTLINES.get(week, f"Week {week} outline is not defined yet.")


def search_topic_matches(query: str) -> list[dict[str, str | int]]:
    needle = query.strip().lower()
    return [
        {"week": week, "outline": outline}
        for week, outline in WEEK_OUTLINES.items()
        if needle in outline.lower()
    ]


def build_weekly_recap_prompt(week: int, audience: str) -> str:
    outline = get_week_outline_text(week)
    return (
        f"Write a concise Week {week} recap for {audience}.\n"
        f"Use this outline as grounding: {outline}\n"
        "Include key concepts, one practical example, and one follow-up question."
    )
