from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters, stdio_client
from openai import OpenAI
import tiktoken

PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_OPENROUTER_MODEL = "openai/gpt-4.1-mini"


def load_local_env() -> None:
    """Load local environment variables if a .env file exists."""
    load_dotenv(PROJECT_ROOT / ".env", override=False)


def get_openrouter_settings() -> dict[str, Any]:
    load_local_env()
    return {
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "base_url": os.getenv("OPENROUTER_BASE_URL", DEFAULT_OPENROUTER_BASE_URL),
        "model": os.getenv("OPENROUTER_MODEL", DEFAULT_OPENROUTER_MODEL),
        "referer": os.getenv("OPENROUTER_REFERER"),
    }


def build_openrouter_client() -> OpenAI | None:
    settings = get_openrouter_settings()
    api_key = settings["api_key"]
    if not api_key:
        return None

    headers = {"X-Title": "week2-labs"}
    if settings["referer"]:
        headers["HTTP-Referer"] = settings["referer"]

    return OpenAI(
        api_key=api_key,
        base_url=settings["base_url"],
        default_headers=headers,
    )


def pretty_json(value: Any) -> str:
    def _default(obj: Any) -> Any:
        if hasattr(obj, "model_dump"):
            return obj.model_dump()
        if isinstance(obj, Path):
            return str(obj)
        return str(obj)

    return json.dumps(value, ensure_ascii=False, indent=2, default=_default)


def build_weather_tools() -> list[dict[str, Any]]:
    return [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Return a simple demo weather summary for a city.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {
                            "type": "string",
                            "description": "City name to look up.",
                        },
                        "unit": {
                            "type": "string",
                            "enum": ["celsius", "fahrenheit"],
                            "description": "Temperature unit.",
                        },
                    },
                    "required": ["city"],
                },
            },
        }
    ]


def execute_demo_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name != "get_weather":
        raise ValueError(f"Unsupported demo tool: {name}")

    city = arguments["city"]
    unit = arguments.get("unit", "celsius")
    if unit == "fahrenheit":
        temperature = 73
        unit_label = "F"
    else:
        temperature = 23
        unit_label = "C"

    return {
        "city": city,
        "temperature": temperature,
        "unit": unit,
        "summary": f"{city} is {temperature}{unit_label} with light clouds.",
        "source": "local demo tool",
    }


def get_encoding(model: str = "gpt-4o-mini") -> tiktoken.Encoding:
    try:
        return tiktoken.encoding_for_model(model)
    except KeyError:
        return tiktoken.get_encoding("cl100k_base")


def token_breakdown(text: str, model: str = "gpt-4o-mini") -> dict[str, Any]:
    encoding = get_encoding(model)
    token_ids = encoding.encode(text)
    pieces = [encoding.decode([token_id]) for token_id in token_ids]
    return {
        "model_hint": model,
        "text": text,
        "token_count": len(token_ids),
        "token_ids": token_ids,
        "token_pieces": pieces,
    }


def compare_token_examples(examples: list[str], model: str = "gpt-4o-mini") -> list[dict[str, Any]]:
    return [token_breakdown(example, model=model) for example in examples]


async def inspect_filesystem_mcp(allowed_directory: str | Path) -> dict[str, Any]:
    allowed_directory = Path(allowed_directory).resolve()
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-filesystem", str(allowed_directory)],
        cwd=str(allowed_directory),
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            initialize_result = await session.initialize()
            tools = await session.list_tools()

    return {
        "allowed_directory": str(allowed_directory),
        "protocol_version": initialize_result.protocolVersion,
        "server_info": initialize_result.serverInfo.model_dump(),
        "tool_count": len(tools.tools),
        "tools": [
            {
                "name": tool.name,
                "title": tool.title,
                "read_only": getattr(tool.annotations, "readOnlyHint", None),
                "destructive": getattr(tool.annotations, "destructiveHint", None),
                "description": tool.description,
            }
            for tool in tools.tools
        ],
    }


async def call_filesystem_mcp_tool(
    allowed_directory: str | Path,
    tool_name: str,
    arguments: dict[str, Any],
) -> dict[str, Any]:
    allowed_directory = Path(allowed_directory).resolve()
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-filesystem", str(allowed_directory)],
        cwd=str(allowed_directory),
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, arguments)

    text_content = []
    for item in result.content:
        if hasattr(item, "text"):
            text_content.append(item.text)

    return {
        "tool_name": tool_name,
        "arguments": arguments,
        "is_error": result.isError,
        "structured_content": result.structuredContent,
        "text_content": text_content,
    }
