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
DEFAULT_OPENAI_BASE_URL = "https://api.openai.com/v1"
DEFAULT_OPENAI_MODEL = "gpt-5-mini"
DEFAULT_OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_OPENROUTER_MODEL = "openai/gpt-oss-120b"


def load_local_env() -> None:
    """Load local environment variables if a .env file exists."""
    load_dotenv(PROJECT_ROOT / ".env", override=False)


def get_openai_settings() -> dict[str, Any]:
    load_local_env()
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if openrouter_api_key or not openai_api_key:
        return {
            "provider": "openrouter",
            "api_key": openrouter_api_key,
            "base_url": os.getenv("OPENROUTER_BASE_URL", DEFAULT_OPENROUTER_BASE_URL),
            "model": os.getenv("OPENROUTER_MODEL", DEFAULT_OPENROUTER_MODEL),
        }

    return {
        "provider": "openai",
        "api_key": openai_api_key,
        "base_url": os.getenv("OPENAI_BASE_URL", DEFAULT_OPENAI_BASE_URL),
        "model": os.getenv("OPENAI_MODEL", DEFAULT_OPENAI_MODEL),
    }


def build_openai_client() -> OpenAI | None:
    settings = get_openai_settings()
    api_key = settings["api_key"]
    if not api_key:
        return None

    return OpenAI(
        api_key=api_key,
        base_url=settings["base_url"],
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
        temperature = 26
        unit_label = "C"

    return {
        "city": city,
        "temperature": temperature,
        "unit": unit,
        "summary": f"{city} is {temperature}{unit_label} with light clouds.",
        "source": "local demo tool",
    }


def summarize_response(response: Any) -> dict[str, Any]:
    payload = response.model_dump() if hasattr(response, "model_dump") else response
    output_items = payload.get("output", [])
    summary: list[dict[str, Any]] = []

    for item in output_items:
        entry: dict[str, Any] = {"type": item.get("type")}

        if item.get("type") == "message":
            entry["role"] = item.get("role")
            entry["status"] = item.get("status")
            entry["content_types"] = [content.get("type") for content in item.get("content", [])]
            entry["text"] = "".join(
                content.get("text", "")
                for content in item.get("content", [])
                if content.get("type") == "output_text"
            )
        elif item.get("type") == "function_call":
            entry["name"] = item.get("name")
            entry["arguments"] = item.get("arguments")
            entry["call_id"] = item.get("call_id")
        else:
            for key in ("id", "name", "arguments", "status", "role"):
                if key in item:
                    entry[key] = item[key]

        summary.append(entry)

    output_text = payload.get("output_text")
    if not output_text:
        text_blocks = []
        for item in output_items:
            if item.get("type") == "message":
                for content in item.get("content", []):
                    if content.get("type") == "output_text":
                        text_blocks.append(content.get("text", ""))
        output_text = "\n".join(text_blocks).strip()

    return {
        "id": payload.get("id"),
        "model": payload.get("model"),
        "status": payload.get("status"),
        "output_text": output_text,
        "output_items": summary,
    }


def response_to_markdown(response: Any) -> str:
    return summarize_response(response)["output_text"]


def get_encoding(model: str = DEFAULT_OPENAI_MODEL) -> tiktoken.Encoding:
    try:
        return tiktoken.encoding_for_model(model)
    except KeyError:
        return tiktoken.get_encoding("cl100k_base")


def token_breakdown(text: str, model: str = DEFAULT_OPENAI_MODEL) -> dict[str, Any]:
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


def compare_token_examples(examples: list[str], model: str = DEFAULT_OPENAI_MODEL) -> list[dict[str, Any]]:
    return [token_breakdown(example, model=model) for example in examples]


def _strip_json_schema_metadata(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            key: _strip_json_schema_metadata(inner)
            for key, inner in value.items()
            if key not in {"$schema"}
        }
    if isinstance(value, list):
        return [_strip_json_schema_metadata(item) for item in value]
    return value


def build_openai_tools_from_mcp(mcp_tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
    openai_tools: list[dict[str, Any]] = []
    for tool in mcp_tools:
        annotations = tool.get("annotations") or {}
        flags = []
        if annotations.get("readOnlyHint"):
            flags.append("read-only")
        if annotations.get("destructiveHint"):
            flags.append("destructive")
        if annotations.get("idempotentHint"):
            flags.append("idempotent")

        description = tool.get("description") or ""
        if flags:
            description = f"{description} [{', '.join(flags)}]"

        openai_tools.append(
            {
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": description.strip(),
                    "parameters": _strip_json_schema_metadata(
                        tool.get("input_schema")
                        or {"type": "object", "properties": {}, "additionalProperties": False}
                    ),
                },
            }
        )
    return openai_tools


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
        "capabilities": initialize_result.capabilities.model_dump(),
        "server_info": initialize_result.serverInfo.model_dump(),
        "instructions": initialize_result.instructions,
        "tool_count": len(tools.tools),
        "tools": [
            {
                "name": tool.name,
                "title": tool.title,
                "input_schema": tool.inputSchema,
                "output_schema": tool.outputSchema,
                "annotations": tool.annotations.model_dump() if tool.annotations else None,
                "execution": tool.execution.model_dump() if tool.execution else None,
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
