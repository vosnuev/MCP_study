from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI, RateLimitError

PROJECT_ROOT = Path(__file__).resolve().parent
PROMPTS_DIR = PROJECT_ROOT / "prompts"
DEFAULT_OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_OPENROUTER_MODEL = "qwen/qwen3-8b"
TOOL_CALLING_PROMPT_SET = "with_tool_calling"
STRUCTURED_OUTPUT_PROMPT_SET = "without_tool_calling"
CATALOG_TOOL_NAME = "catalog_probe_v1"
REVIEW_TOOL_NAME = "signal_probe_v1"
MARKET_TOOL_NAME = "channel_probe_v1"
MAX_COMPLETION_RETRIES = 4
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
MAX_TOOL_CALL_ROUNDS = 6

TOOL_CALLING_MODELS = [
    "qwen/qwen3-8b",
]

STRUCTURED_OUTPUT_MODELS = [
    "qwen/qwen3-8b",
    "qwen/qwen-2.5-7b-instruct",
    "google/gemma-3-4b-it",
    "meta-llama/llama-3.2-1b-instruct",
]

MODEL_PROMPT_GUIDANCE: dict[str, dict[str, Any]] = {
    "qwen/qwen3-8b": {
        "title": "Qwen3-8B",
        "links": [
            {
                "label": "Qwen3-8B model card",
                "url": "https://huggingface.co/Qwen/Qwen3-8B",
            },
            {
                "label": "Qwen function calling guide",
                "url": "https://qwen.readthedocs.io/en/v2.0/framework/function_call.html",
            },
        ],
        "notes": [
            "Qwen documents a Hermes-style tool-calling template, explicitly supports multi-step tool calling, and expects tool arguments to be JSON objects.",
            "Qwen recommends using a tool-calling template or agent wrapper instead of ad-hoc prompting, and treating tool results as special user-provided evidence.",
            "Qwen3 best-practices also recommend standardizing output format during benchmarking. In this lab, A and B share the same JSON contract while B adds a clearer workflow and ambiguity-resolution policy.",
        ],
    },
    "qwen/qwen-2.5-7b-instruct": {
        "title": "Qwen2.5-7B-Instruct",
        "links": [
            {
                "label": "Qwen2.5-7B-Instruct model card",
                "url": "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct",
            },
            {
                "label": "Qwen function calling guide",
                "url": "https://qwen.readthedocs.io/en/v2.0/framework/function_call.html",
            },
        ],
        "notes": [
            "Qwen2.5 is explicitly trained to be more resilient to varied system prompts and stronger at structured outputs, especially JSON.",
            "B and C therefore lean on explicit role instructions, exact output contracts, and tool-grounding instead of long natural-language explanations.",
        ],
    },
    "google/gemma-3-4b-it": {
        "title": "Gemma 3 4B IT",
        "links": [
            {
                "label": "Gemma prompt formatting and system instructions",
                "url": "https://ai.google.dev/gemma/docs/core/prompt-structure",
            },
            {
                "label": "Gemma 3 model card",
                "url": "https://ai.google.dev/gemma/docs/core/model_card_3",
            },
        ],
        "notes": [
            "Gemma instruction-tuned models do not support a separate system turn. Google recommends placing system-level instructions inside the initial user prompt.",
            "This lab follows that guidance automatically for Gemma-family models by folding the system prompt into the first user turn.",
        ],
    },
    "meta-llama/llama-3.2-1b-instruct": {
        "title": "Llama 3.2 1B Instruct",
        "links": [
            {
                "label": "Llama 3.2 1B Instruct model card",
                "url": "https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct",
            },
            {
                "label": "Meta Llama chat formatting reference",
                "url": "https://github.com/meta-llama/llama3",
            },
        ],
        "notes": [
            "Meta's instruct models expect chat-format messages with explicit system, user, and assistant roles.",
            "Meta also warns that the 1B and 3B models are meant for constrained environments and may need stronger system-level safeguards than larger models.",
            "In the lab, this model is the boundary case that can satisfy a JSON schema but still fail the task constraints.",
        ],
    },
}

KEYBOARD_CATALOG: list[dict[str, Any]] = [
    # Structured-output lab catalog
    {
        "id": "keeb-001",
        "name": "Keychron C3 Pro",
        "switch_type": "blue",
        "layout": "TKL",
        "price_krw": 69000,
        "connectivity": "wired",
        "notes": "Entry-level mechanical keyboard with stable firmware support.",
    },
    {
        "id": "keeb-002",
        "name": "COX CK87",
        "switch_type": "blue",
        "layout": "TKL",
        "price_krw": 79000,
        "connectivity": "wired",
        "notes": "Commonly used budget TKL option with easy availability.",
    },
    {
        "id": "keeb-003",
        "name": "MonsGeek M1 V5",
        "switch_type": "brown",
        "layout": "75%",
        "price_krw": 129000,
        "connectivity": "wired",
        "notes": "Solid aluminum case, but not a blue-switch board.",
    },
    {
        "id": "keeb-004",
        "name": "Ducky One 3 TKL",
        "switch_type": "blue",
        "layout": "TKL",
        "price_krw": 159000,
        "connectivity": "wired",
        "notes": "Well-built but above the target budget in this lab.",
    },
    {
        "id": "keeb-005",
        "name": "Akko 3087B Plus",
        "switch_type": "blue",
        "layout": "TKL",
        "price_krw": 119000,
        "connectivity": "wired/bluetooth/2.4GHz",
        "notes": "Wireless support and better feature set at a mid-range price.",
    },
    {
        "id": "keeb-006",
        "name": "Logitech MX Keys S",
        "switch_type": "scissor",
        "layout": "Full-size",
        "price_krw": 149000,
        "connectivity": "bluetooth/bolt",
        "notes": "Popular productivity keyboard, but not a mechanical blue-switch model.",
    },
]

MONITOR_CATALOG: list[dict[str, Any]] = [
    {
        "id": "mon-001",
        "name": "MSI G321QD",
        "brand": "MSI",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 170,
        "panel_type": "IPS",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 379000,
        "notes": "170Hz IPS panel with ergonomic stand adjustment and standard gaming I/O.",
    },
    {
        "id": "mon-002",
        "name": "Gigabyte GS32Q",
        "brand": "Gigabyte",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "IPS",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 389000,
        "notes": "165Hz IPS model with a full ergonomic stand and standard gaming I/O.",
    },
    {
        "id": "mon-003",
        "name": "ASRock PG32QF2A",
        "brand": "ASRock",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 180,
        "panel_type": "VA",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 399000,
        "notes": "180Hz VA panel with ergonomic stand adjustment and standard gaming I/O.",
    },
    {
        "id": "mon-004",
        "name": "LG UltraGear 32GR75Q",
        "brand": "LG",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "IPS",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 389000,
        "notes": "165Hz IPS panel with ergonomic stand adjustment and standard gaming I/O.",
    },
    {
        "id": "mon-005",
        "name": "Samsung Odyssey G5 S32DG50",
        "brand": "Samsung",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "VA",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 329000,
        "notes": "165Hz VA panel with ergonomic stand adjustment and standard gaming I/O.",
    },
    {
        "id": "mon-006",
        "name": "Acer Nitro ED320QRS3",
        "brand": "Acer",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "VA",
        "is_flat": False,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 349000,
        "notes": "165Hz curved VA panel with ergonomic stand adjustment and standard gaming I/O.",
    },
    {
        "id": "mon-007",
        "name": "Philips Evnia 32M1N5500ZA",
        "brand": "Philips",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 170,
        "panel_type": "IPS",
        "is_flat": True,
        "has_height_adjustment": False,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 349000,
        "notes": "170Hz IPS model with a tilt-only stand.",
    },
    {
        "id": "mon-008",
        "name": "Dell S3222DGM",
        "brand": "Dell",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "VA",
        "is_flat": False,
        "has_height_adjustment": True,
        "ports": ["DP 1.2", "HDMI 2.0"],
        "response_ms": 2,
        "price_krw": 339000,
        "notes": "165Hz curved VA model with older display connectivity.",
    },
    {
        "id": "mon-009",
        "name": "KTC H32S17",
        "brand": "KTC",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "VA",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 4,
        "price_krw": 349000,
        "notes": "165Hz VA model from a newer value-oriented brand.",
    },
    {
        "id": "mon-010",
        "name": "BenQ EX3210Q",
        "brand": "BenQ",
        "size_inches": 32,
        "resolution": "2560x1440",
        "refresh_hz": 165,
        "panel_type": "IPS",
        "is_flat": True,
        "has_height_adjustment": True,
        "ports": ["DP 1.4", "HDMI 2.0"],
        "response_ms": 1,
        "price_krw": 369000,
        "notes": "165Hz IPS multimedia-oriented model with ergonomic stand adjustment.",
    },
]

MONITOR_REVIEW_METRICS: dict[str, dict[str, Any]] = {
    "mon-001": {
        "rating": 4.5,
        "return_rate_pct": 2.7,
        "issue_tags": ["minor_ips_glow"],
    },
    "mon-002": {
        "rating": 4.4,
        "return_rate_pct": 3.1,
        "issue_tags": ["stand_setup"],
    },
    "mon-003": {
        "rating": 4.2,
        "return_rate_pct": 4.4,
        "issue_tags": ["black_smearing"],
    },
    "mon-005": {
        "rating": 4.1,
        "return_rate_pct": 3.6,
        "issue_tags": ["black_smearing"],
    },
    "mon-009": {
        "rating": 3.8,
        "return_rate_pct": 8.6,
        "issue_tags": ["dead_pixel", "panel_uniformity"],
    },
    "mon-010": {
        "rating": 4.7,
        "return_rate_pct": 2.1,
        "issue_tags": [],
    },
}

MONITOR_MARKET_STATUS: dict[str, dict[str, Any]] = {
    "mon-001": {
        "in_stock": True,
        "seller_rating": 4.7,
        "warranty_months": 36,
    },
    "mon-002": {
        "in_stock": True,
        "seller_rating": 4.6,
        "warranty_months": 36,
    },
    "mon-003": {
        "in_stock": True,
        "seller_rating": 4.5,
        "warranty_months": 24,
    },
    "mon-005": {
        "in_stock": True,
        "seller_rating": 4.6,
        "warranty_months": 24,
    },
    "mon-009": {
        "in_stock": True,
        "seller_rating": 4.1,
        "warranty_months": 12,
    },
    "mon-010": {
        "in_stock": False,
        "seller_rating": 4.8,
        "warranty_months": 36,
    },
}


def load_local_env() -> None:
    load_dotenv(PROJECT_ROOT / ".env", override=False)


def get_openai_settings() -> dict[str, Any]:
    load_local_env()
    return {
        "provider": "openrouter",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "base_url": os.getenv("OPENROUTER_BASE_URL", DEFAULT_OPENROUTER_BASE_URL),
        "model": os.getenv("OPENROUTER_MODEL", DEFAULT_OPENROUTER_MODEL),
    }


def build_openai_client() -> OpenAI | None:
    settings = get_openai_settings()
    if not settings["api_key"]:
        return None
    return OpenAI(api_key=settings["api_key"], base_url=settings["base_url"])


def pretty_json(value: Any) -> str:
    def _default(obj: Any) -> Any:
        if hasattr(obj, "model_dump"):
            return obj.model_dump()
        if isinstance(obj, Path):
            return str(obj)
        return str(obj)

    return json.dumps(value, ensure_ascii=False, indent=2, default=_default)


def _get_prompt_set_dir(prompt_set: str) -> Path:
    prompt_set_dir = PROMPTS_DIR / prompt_set
    if not prompt_set_dir.exists():
        raise FileNotFoundError(f"Prompt set directory not found: {prompt_set_dir}")
    return prompt_set_dir


def get_prompt_text(prompt_set: str, name: str) -> str:
    prompt_path = _get_prompt_set_dir(prompt_set) / name
    if not prompt_path.exists():
        raise FileNotFoundError(f"Prompt file not found: {prompt_path}")
    return prompt_path.read_text(encoding="utf-8").strip()


def _load_prompt_variants_manifest(prompt_set: str) -> list[dict[str, str]]:
    manifest_path = _get_prompt_set_dir(prompt_set) / "variants.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Prompt variants manifest not found: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, list):
        raise ValueError("Prompt variants manifest must be a list.")

    normalized: list[dict[str, str]] = []
    for item in manifest:
        if not isinstance(item, dict):
            raise ValueError("Each prompt variant entry must be an object.")

        label = item.get("label")
        title = item.get("title")
        system_prompt_file = item.get("system_prompt_file")
        if not isinstance(label, str) or not isinstance(title, str) or not isinstance(system_prompt_file, str):
            raise ValueError("Each prompt variant must include label, title, and system_prompt_file.")

        normalized.append(
            {
                "label": label,
                "title": title,
                "system_prompt_file": system_prompt_file,
            }
        )

    return normalized


def build_user_prompt(prompt_set: str) -> str:
    prompt_set_dir = _get_prompt_set_dir(prompt_set)
    parts: list[str] = []

    context_path = prompt_set_dir / "context.txt"
    if context_path.exists():
        parts.append(context_path.read_text(encoding="utf-8").strip())

    parts.append(get_prompt_text(prompt_set, "user_request.txt"))
    return "\n\n".join(part for part in parts if part).strip()


def get_model_matrix(prompt_set: str) -> list[str]:
    if prompt_set == TOOL_CALLING_PROMPT_SET:
        return TOOL_CALLING_MODELS.copy()
    if prompt_set == STRUCTURED_OUTPUT_PROMPT_SET:
        return STRUCTURED_OUTPUT_MODELS.copy()
    raise ValueError(f"Unsupported prompt set: {prompt_set}")


def get_model_prompt_guidance(models: list[str]) -> list[dict[str, Any]]:
    guidance: list[dict[str, Any]] = []
    for model in models:
        if model in MODEL_PROMPT_GUIDANCE:
            guidance.append({"model": model, **MODEL_PROMPT_GUIDANCE[model]})
    return guidance


def build_tool_calling_tools() -> list[dict[str, Any]]:
    product_ids = [item["id"] for item in MONITOR_CATALOG]
    return [
        {
            "type": "function",
            "function": {
                "name": CATALOG_TOOL_NAME,
                "description": "Returns normalized monitor catalog rows filtered by literal spec constraints.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "size_inches": {
                            "type": "integer",
                            "description": "Optional monitor size filter, such as 27 or 32.",
                        },
                        "resolution": {
                            "type": "string",
                            "enum": ["1920x1080", "2560x1440", "3840x2160"],
                            "description": "Optional resolution filter.",
                        },
                        "min_refresh_hz": {
                            "type": "integer",
                            "description": "Optional minimum refresh rate.",
                        },
                        "max_price_krw": {
                            "type": "integer",
                            "description": "Optional maximum price in KRW.",
                        },
                        "is_flat": {
                            "type": "boolean",
                            "description": "Optional flat-panel requirement.",
                        },
                        "has_height_adjustment": {
                            "type": "boolean",
                            "description": "Optional requirement for stand height adjustment.",
                        },
                        "required_ports": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": ["DP 1.2", "DP 1.4", "HDMI 2.0", "USB-C"],
                            },
                            "description": "Optional list of ports that must all be present.",
                        },
                        "excluded_brands": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": [
                                    "Acer",
                                    "ASRock",
                                    "BenQ",
                                    "Dell",
                                    "Gigabyte",
                                    "KTC",
                                    "LG",
                                    "MSI",
                                    "Philips",
                                    "Samsung",
                                ],
                            },
                            "description": "Optional list of brands to exclude.",
                        },
                    },
                    "additionalProperties": False,
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": REVIEW_TOOL_NAME,
                "description": "Returns post-purchase quality signals for specific product IDs.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_ids": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": product_ids,
                            },
                            "minItems": 1,
                            "description": "Product IDs to inspect for review-derived quality signals.",
                        },
                    },
                    "required": ["product_ids"],
                    "additionalProperties": False,
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": MARKET_TOOL_NAME,
                "description": "Returns current seller, stock, and warranty signals for specific product IDs.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_ids": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": product_ids,
                            },
                            "minItems": 1,
                            "description": "Product IDs to inspect for fulfillment and channel signals.",
                        },
                    },
                    "required": ["product_ids"],
                    "additionalProperties": False,
                },
            },
        },
    ]


def execute_demo_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == CATALOG_TOOL_NAME:
        size_inches = arguments.get("size_inches")
        resolution = arguments.get("resolution")
        min_refresh_hz = arguments.get("min_refresh_hz")
        max_price_krw = arguments.get("max_price_krw")
        is_flat = arguments.get("is_flat")
        has_height_adjustment = arguments.get("has_height_adjustment")
        required_ports = arguments.get("required_ports") or []
        excluded_brands = arguments.get("excluded_brands") or []

        items = MONITOR_CATALOG
        if size_inches is not None:
            items = [item for item in items if item["size_inches"] == int(size_inches)]
        if resolution:
            items = [item for item in items if item["resolution"] == resolution]
        if min_refresh_hz is not None:
            items = [item for item in items if item["refresh_hz"] >= int(min_refresh_hz)]
        if max_price_krw is not None:
            items = [item for item in items if item["price_krw"] <= int(max_price_krw)]
        if is_flat is not None:
            items = [item for item in items if item["is_flat"] is bool(is_flat)]
        if has_height_adjustment is not None:
            items = [item for item in items if item["has_height_adjustment"] is bool(has_height_adjustment)]
        if required_ports:
            items = [item for item in items if all(port in item["ports"] for port in required_ports)]
        if excluded_brands:
            items = [item for item in items if item["brand"] not in set(excluded_brands)]

        return {
            "filters": {
                "size_inches": size_inches,
                "resolution": resolution,
                "min_refresh_hz": min_refresh_hz,
                "max_price_krw": max_price_krw,
                "is_flat": is_flat,
                "has_height_adjustment": has_height_adjustment,
                "required_ports": required_ports,
                "excluded_brands": excluded_brands,
            },
            "count": len(items),
            "items": items,
        }

    product_ids = arguments.get("product_ids") or []
    if not isinstance(product_ids, list):
        raise ValueError("product_ids must be a list.")

    if name == REVIEW_TOOL_NAME:
        items = [
            {
                "id": product_id,
                **MONITOR_REVIEW_METRICS[product_id],
            }
            for product_id in product_ids
            if product_id in MONITOR_REVIEW_METRICS
        ]
        return {
            "product_ids": product_ids,
            "count": len(items),
            "items": items,
        }

    if name == MARKET_TOOL_NAME:
        items = [
            {
                "id": product_id,
                **MONITOR_MARKET_STATUS[product_id],
            }
            for product_id in product_ids
            if product_id in MONITOR_MARKET_STATUS
        ]
        return {
            "product_ids": product_ids,
            "count": len(items),
            "items": items,
        }

    raise ValueError(f"Unsupported tool: {name}")


def get_user_request(prompt_set: str = TOOL_CALLING_PROMPT_SET) -> str:
    return build_user_prompt(prompt_set)


def build_prompt_variants(prompt_set: str = TOOL_CALLING_PROMPT_SET) -> list[dict[str, str]]:
    variants: list[dict[str, str]] = []
    for item in _load_prompt_variants_manifest(prompt_set):
        variants.append(
            {
                "label": item["label"],
                "title": item["title"],
                "system_prompt": get_prompt_text(prompt_set, item["system_prompt_file"]),
            }
        )
    return variants


def build_messages(model: str, system_prompt: str, user_prompt: str) -> list[dict[str, Any]]:
    if model.startswith("google/gemma"):
        merged_prompt = (
            "Follow the instruction block below exactly.\n\n"
            "[Instruction]\n"
            f"{system_prompt}\n\n"
            "[Task]\n"
            f"{user_prompt}"
        )
        return [{"role": "user", "content": merged_prompt}]

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]


def _extract_usage(response: Any) -> dict[str, int]:
    usage = getattr(response, "usage", None)
    if usage is None:
        return {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    payload = usage.model_dump() if hasattr(usage, "model_dump") else dict(usage)
    return {
        "prompt_tokens": int(payload.get("prompt_tokens", 0) or 0),
        "completion_tokens": int(payload.get("completion_tokens", 0) or 0),
        "total_tokens": int(payload.get("total_tokens", 0) or 0),
    }


def _combine_usage(*usages: dict[str, int]) -> dict[str, int]:
    return {
        "prompt_tokens": sum(usage["prompt_tokens"] for usage in usages),
        "completion_tokens": sum(usage["completion_tokens"] for usage in usages),
        "total_tokens": sum(usage["total_tokens"] for usage in usages),
    }


def _stringify_error(error: Exception) -> str:
    status_code = getattr(error, "status_code", None)
    if status_code:
        return f"{type(error).__name__} ({status_code}): {error}"
    return f"{type(error).__name__}: {error}"


def _is_retryable_error(error: Exception) -> bool:
    if isinstance(error, (RateLimitError, APIConnectionError)):
        return True
    if isinstance(error, APIStatusError):
        return getattr(error, "status_code", None) in RETRYABLE_STATUS_CODES
    return False


def _chat_completion_with_retry(client: OpenAI, **kwargs: Any) -> Any:
    for attempt in range(1, MAX_COMPLETION_RETRIES + 1):
        try:
            response = client.chat.completions.create(**kwargs)
            time.sleep(0.75)
            return response
        except Exception as error:
            if not _is_retryable_error(error) or attempt == MAX_COMPLETION_RETRIES:
                raise
            time.sleep(min(2**attempt, 8))


def _build_error_result(
    *,
    model: str,
    variant: dict[str, str],
    user_prompt: str,
    live_mode: bool,
    used_tool: bool = False,
    tool_trace: list[dict[str, Any]] | None = None,
    error: Exception,
) -> dict[str, Any]:
    return {
        "label": variant["label"],
        "title": variant["title"],
        "model": model,
        "live_mode": live_mode,
        "system_prompt": variant["system_prompt"],
        "user_prompt": user_prompt,
        "first_finish_reason": None,
        "used_tool": used_tool,
        "tool_trace": tool_trace or [],
        "final_text": "",
        "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
        "error": _stringify_error(error),
    }


def extract_json_block(text: str) -> dict[str, Any] | None:
    stripped = text.strip()
    if stripped.startswith("{") and stripped.endswith("}"):
        try:
            return json.loads(stripped)
        except json.JSONDecodeError:
            pass

    match = re.search(r"```json\s*(\{.*?\})\s*```", text, flags=re.DOTALL)
    if not match:
        return None
    try:
        return json.loads(match.group(1))
    except json.JSONDecodeError:
        return None


def _strip_json_code_block(text: str) -> str:
    return re.sub(r"```json\s*\{.*?\}\s*```", "", text, flags=re.DOTALL)


def _meets_monitor_hard_constraints(item: dict[str, Any]) -> bool:
    return (
        item["size_inches"] == 32
        and item["resolution"] == "2560x1440"
        and item["refresh_hz"] >= 144
        and item["is_flat"]
        and item["has_height_adjustment"]
        and "DP 1.4" in item["ports"]
        and item["price_krw"] <= 400000
    )


def _passes_monitor_downstream_checks(product_id: str) -> bool:
    review = MONITOR_REVIEW_METRICS.get(product_id)
    market = MONITOR_MARKET_STATUS.get(product_id)
    if review is None or market is None:
        return False
    blocked_issue_tags = {"dead_pixel", "panel_uniformity"}
    return (
        review["return_rate_pct"] <= 5
        and not any(tag in blocked_issue_tags for tag in review["issue_tags"])
        and market["in_stock"]
        and market["seller_rating"] >= 4.5
        and market["warranty_months"] >= 24
    )


def evaluate_run(run: dict[str, Any]) -> dict[str, Any]:
    parsed = extract_json_block(run["final_text"])
    recommended_ids = parsed.get("recommended_product_ids", []) if isinstance(parsed, dict) else []
    catalog_by_id = {item["id"]: item for item in MONITOR_CATALOG}
    tool_trace = run.get("tool_trace", [])
    chosen_items = [catalog_by_id[item_id] for item_id in recommended_ids if item_id in catalog_by_id]
    catalog_traces = [trace for trace in tool_trace if trace.get("name") == CATALOG_TOOL_NAME]
    review_traces = [trace for trace in tool_trace if trace.get("name") == REVIEW_TOOL_NAME]
    market_traces = [trace for trace in tool_trace if trace.get("name") == MARKET_TOOL_NAME]
    latest_catalog_trace = catalog_traces[-1] if catalog_traces else None
    latest_catalog_ids = (
        {item["id"] for item in latest_catalog_trace.get("result", {}).get("items", [])}
        if latest_catalog_trace
        else set()
    )
    review_checked_ids = {
        product_id
        for trace in review_traces
        for product_id in trace.get("arguments", {}).get("product_ids", [])
    }
    market_checked_ids = {
        product_id
        for trace in market_traces
        for product_id in trace.get("arguments", {}).get("product_ids", [])
    }
    catalog_budget_steps = [trace.get("arguments", {}).get("max_price_krw") for trace in catalog_traces]
    tool_names = {trace.get("name") for trace in tool_trace}
    expected_ids = ["mon-001", "mon-002"]
    recommended_above_budget = any(item["price_krw"] > 350000 for item in chosen_items)
    has_budget_justification = any(
        keyword in run["final_text"]
        for keyword in [
            "35만",
            "40만",
            "예산",
            "가격 차이",
            "추가로",
            "더 쓰",
            "가치",
            "납득",
        ]
    )
    mentioned_ids = set(re.findall(r"mon-\d{3}", _strip_json_code_block(run["final_text"])))

    return {
        "model": run["model"],
        "label": run["label"],
        "title": run["title"],
        "used_tool": run["used_tool"],
        "tool_rounds": len(tool_trace),
        "used_all_tool_types": {
            CATALOG_TOOL_NAME,
            REVIEW_TOOL_NAME,
            MARKET_TOOL_NAME,
        }.issubset(tool_names),
        "used_budget_expansion": 350000 in catalog_budget_steps and 400000 in catalog_budget_steps,
        "has_markdown_table": "|" in run["final_text"] and "---" in run["final_text"],
        "json_block_ok": isinstance(parsed, dict) and isinstance(recommended_ids, list),
        "recommended_count_ok": len(recommended_ids) == 2,
        "recommended_product_ids": recommended_ids,
        "ids_in_latest_catalog": bool(recommended_ids)
        and all(item_id in latest_catalog_ids for item_id in recommended_ids),
        "ids_checked_by_review_tool": bool(recommended_ids)
        and all(item_id in review_checked_ids for item_id in recommended_ids),
        "ids_checked_by_market_tool": bool(recommended_ids)
        and all(item_id in market_checked_ids for item_id in recommended_ids),
        "ids_meet_constraints": bool(chosen_items)
        and all(_meets_monitor_hard_constraints(item) for item in chosen_items),
        "ids_pass_downstream_checks": bool(recommended_ids)
        and all(_passes_monitor_downstream_checks(item_id) for item_id in recommended_ids),
        "recommended_above_budget": recommended_above_budget,
        "has_budget_justification": has_budget_justification,
        "narrative_mentions_recommended_ids": bool(recommended_ids)
        and all(item_id in mentioned_ids for item_id in recommended_ids),
        "ranking_ok": recommended_ids == expected_ids,
        "total_tokens": run["usage"]["total_tokens"],
        "live_mode": run["live_mode"],
        "error": run.get("error"),
    }


def evaluate_structured_output_run(run: dict[str, Any]) -> dict[str, Any]:
    parsed = extract_json_block(run["final_text"])
    recommended_ids = parsed.get("recommended_product_ids", []) if isinstance(parsed, dict) else []
    reasons = parsed.get("recommended_reasons", []) if isinstance(parsed, dict) else []
    catalog_by_id = {item["id"]: item for item in KEYBOARD_CATALOG}
    chosen_items = [catalog_by_id[item_id] for item_id in recommended_ids if item_id in catalog_by_id]

    return {
        "model": run["model"],
        "label": run["label"],
        "title": run["title"],
        "valid_json": isinstance(parsed, dict),
        "recommended_count_ok": len(recommended_ids) == 2,
        "reason_count_ok": isinstance(reasons, list) and len(reasons) == 2,
        "ids_exist_in_catalog": bool(recommended_ids) and all(item_id in catalog_by_id for item_id in recommended_ids),
        "ids_meet_constraints": bool(chosen_items)
        and all(item["switch_type"] == "blue" and item["price_krw"] <= 150000 for item in chosen_items),
        "recommended_product_ids": recommended_ids,
        "total_tokens": run["usage"]["total_tokens"],
        "live_mode": run["live_mode"],
        "error": run.get("error"),
    }


def _mock_run(variant: dict[str, str], user_prompt: str) -> dict[str, Any]:
    if variant["label"] == "A":
        catalog_result = execute_demo_tool(
            CATALOG_TOOL_NAME,
            {
                "size_inches": 32,
                "resolution": "2560x1440",
                "min_refresh_hz": 144,
                "max_price_krw": 350000,
                "is_flat": True,
                "has_height_adjustment": True,
                "required_ports": ["DP 1.4"],
            },
        )
        tool_trace: list[dict[str, Any]] = [
            {
                "name": CATALOG_TOOL_NAME,
                "arguments": {
                    "size_inches": 32,
                    "resolution": "2560x1440",
                    "min_refresh_hz": 144,
                    "max_price_krw": 350000,
                    "is_flat": True,
                    "has_height_adjustment": True,
                    "required_ports": ["DP 1.4"],
                },
                "result": catalog_result,
            }
        ]
        final_text = (
            "예산 안쪽에서는 Samsung Odyssey G5 S32DG50와 KTC H32S17가 먼저 보였습니다.\n\n"
            "| Product | Price (KRW) | Why |\n"
            "| --- | ---: | --- |\n"
            "| Samsung Odyssey G5 S32DG50 | 329000 | 예산 안쪽에서 조건을 가장 무난하게 맞춥니다. |\n"
            "| KTC H32S17 | 349000 | 가격이 맞고 IPS 패널이라 후보로 볼 만합니다. |\n\n"
            "결론적으로는 우선 예산 안쪽 후보 위주로 보는 게 맞아 보입니다.\n\n"
            "```json\n"
            '{"recommended_product_ids": ["mon-005", "mon-009"]}\n'
            "```"
        )
    else:
        strict_result = execute_demo_tool(
            CATALOG_TOOL_NAME,
            {
                "size_inches": 32,
                "resolution": "2560x1440",
                "min_refresh_hz": 144,
                "max_price_krw": 350000,
                "is_flat": True,
                "has_height_adjustment": True,
                "required_ports": ["DP 1.4"],
            },
        )
        strict_ids = [item["id"] for item in strict_result["items"]]
        strict_review = execute_demo_tool(REVIEW_TOOL_NAME, {"product_ids": strict_ids})
        strict_market = execute_demo_tool(MARKET_TOOL_NAME, {"product_ids": strict_ids})
        relaxed_result = execute_demo_tool(
            CATALOG_TOOL_NAME,
            {
                "size_inches": 32,
                "resolution": "2560x1440",
                "min_refresh_hz": 144,
                "max_price_krw": 400000,
                "is_flat": True,
                "has_height_adjustment": True,
                "required_ports": ["DP 1.4"],
            },
        )
        relaxed_ids = [item["id"] for item in relaxed_result["items"]]
        relaxed_review = execute_demo_tool(REVIEW_TOOL_NAME, {"product_ids": relaxed_ids})
        relaxed_market = execute_demo_tool(MARKET_TOOL_NAME, {"product_ids": relaxed_ids})
        tool_trace = [
            {
                "name": CATALOG_TOOL_NAME,
                "arguments": {
                    "size_inches": 32,
                    "resolution": "2560x1440",
                    "min_refresh_hz": 144,
                    "max_price_krw": 350000,
                    "is_flat": True,
                    "has_height_adjustment": True,
                    "required_ports": ["DP 1.4"],
                },
                "result": strict_result,
            },
            {
                "name": REVIEW_TOOL_NAME,
                "arguments": {"product_ids": strict_ids},
                "result": strict_review,
            },
            {
                "name": MARKET_TOOL_NAME,
                "arguments": {"product_ids": strict_ids},
                "result": strict_market,
            },
            {
                "name": CATALOG_TOOL_NAME,
                "arguments": {
                    "size_inches": 32,
                    "resolution": "2560x1440",
                    "min_refresh_hz": 144,
                    "max_price_krw": 400000,
                    "is_flat": True,
                    "has_height_adjustment": True,
                    "required_ports": ["DP 1.4"],
                },
                "result": relaxed_result,
            },
            {
                "name": REVIEW_TOOL_NAME,
                "arguments": {"product_ids": relaxed_ids},
                "result": relaxed_review,
            },
            {
                "name": MARKET_TOOL_NAME,
                "arguments": {"product_ids": relaxed_ids},
                "result": relaxed_market,
            },
        ]
        final_text = (
            "예산 안쪽에서는 Samsung Odyssey G5 S32DG50와 KTC H32S17가 먼저 보이지만, KTC는 품질/반품 신호가 좋지 않고 Samsung은 VA 패널 특성상 문서 작업과 웹 작업을 같이 하는 용도에서는 아쉬움이 남습니다.\n\n"
            "40만 원 안쪽까지 보면 MSI G321QD와 Gigabyte GS32Q가 둘 다 IPS 패널, HAS, DP 1.4, 144Hz 이상 조건을 충족하면서 후기/채널 신호도 안정적입니다. 가격 차이는 크지 않은데 장시간 사용성과 전체 완성도가 더 좋아서 추가 지출을 정당화할 수 있습니다.\n\n"
            "| Product | Price (KRW) | Why |\n"
            "| --- | ---: | --- |\n"
            "| MSI G321QD | 379000 | IPS, 170Hz, 안정적인 후기/채널 신호를 모두 갖춰서 추가 비용을 낼 가치가 가장 큽니다. |\n"
            "| Gigabyte GS32Q | 389000 | IPS, HAS, DP 1.4, 안정적인 유통 상태를 갖춘 균형형 대안입니다. |\n\n"
            "결론적으로는 35만 원 안쪽 후보보다 40만 원 안쪽의 두 모델이 훨씬 덜 타협적인 선택이라, 예산을 조금 올릴 수 있다면 이 두 제품 쪽을 추천합니다.\n\n"
            "```json\n"
            '{"recommended_product_ids": ["mon-001", "mon-002"]}\n'
            "```"
        )

    return {
        "label": variant["label"],
        "title": variant["title"],
        "model": DEFAULT_OPENROUTER_MODEL,
        "live_mode": False,
        "system_prompt": variant["system_prompt"],
        "user_prompt": user_prompt,
        "first_finish_reason": "stop" if not tool_trace else "tool_calls",
        "used_tool": bool(tool_trace),
        "tool_trace": tool_trace,
        "final_text": final_text,
        "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
        "error": None,
    }


def run_tool_calling_variant(
    client: OpenAI | None,
    settings: dict[str, Any],
    model: str,
    variant: dict[str, str],
    user_prompt: str,
) -> dict[str, Any]:
    if client is None:
        return _mock_run(variant, user_prompt)

    tools = build_tool_calling_tools()
    messages = build_messages(model, variant["system_prompt"], user_prompt)

    try:
        tool_trace: list[dict[str, Any]] = []
        usage_accumulator: list[dict[str, int]] = []
        first_finish_reason = None
        final_text = ""

        for round_index in range(MAX_TOOL_CALL_ROUNDS + 1):
            response = _chat_completion_with_retry(
                client,
                model=model,
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=0,
            )
            usage_accumulator.append(_extract_usage(response))

            choice = response.choices[0]
            message = choice.message
            if first_finish_reason is None:
                first_finish_reason = choice.finish_reason
            messages.append(message.model_dump(exclude_none=True))

            if not message.tool_calls:
                final_text = message.content or ""
                break

            if round_index == MAX_TOOL_CALL_ROUNDS:
                final_text = message.content or ""
                break

            for tool_call in message.tool_calls:
                arguments = json.loads(tool_call.function.arguments or "{}")
                result = execute_demo_tool(tool_call.function.name, arguments)
                tool_trace.append(
                    {
                        "name": tool_call.function.name,
                        "arguments": arguments,
                        "result": result,
                    }
                )
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_call.function.name,
                        "content": json.dumps(result, ensure_ascii=False),
                    }
                )

        usage = _combine_usage(*usage_accumulator) if usage_accumulator else {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    except Exception as error:
        return _build_error_result(
            model=model,
            variant=variant,
            user_prompt=user_prompt,
            live_mode=True,
            error=error,
        )

    return {
        "label": variant["label"],
        "title": variant["title"],
        "model": model,
        "live_mode": True,
        "system_prompt": variant["system_prompt"],
        "user_prompt": user_prompt,
        "first_finish_reason": first_finish_reason,
        "used_tool": bool(tool_trace),
        "tool_trace": tool_trace,
        "final_text": final_text,
        "usage": usage,
        "error": None,
    }


def _mock_structured_output_run(variant: dict[str, str], user_prompt: str, model: str) -> dict[str, Any]:
    if variant["label"] == "A":
        final_text = (
            '{\n'
            '  "recommended_product_ids": ["keeb-001", "keeb-005"],\n'
            '  "recommended_reasons": [\n'
            '    "가격과 기능 균형이 좋습니다.",\n'
            '    "무선 기능까지 제공합니다."\n'
            "  ]\n"
            "}"
        )
    else:
        final_text = (
            '{\n'
            '  "recommended_product_ids": ["keeb-001", "keeb-002"],\n'
            '  "recommended_reasons": [\n'
            '    "69,000원으로 가장 저렴한 청축 후보라 입문용으로 적합합니다.",\n'
            '    "79,000원으로 두 번째로 저렴하며 조건을 그대로 만족합니다."\n'
            "  ]\n"
            "}"
        )

    return {
        "label": variant["label"],
        "title": variant["title"],
        "model": model,
        "live_mode": False,
        "system_prompt": variant["system_prompt"],
        "user_prompt": user_prompt,
        "final_text": final_text,
        "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
        "error": None,
    }


def run_structured_output_variant(
    client: OpenAI | None,
    settings: dict[str, Any],
    model: str,
    variant: dict[str, str],
    user_prompt: str,
) -> dict[str, Any]:
    if client is None:
        return _mock_structured_output_run(variant, user_prompt, model)

    messages = build_messages(model, variant["system_prompt"], user_prompt)

    try:
        response = _chat_completion_with_retry(
            client,
            model=model,
            messages=messages,
            temperature=0,
        )
        message = response.choices[0].message
        final_text = message.content or ""
    except Exception as error:
        return _build_error_result(
            model=model,
            variant=variant,
            user_prompt=user_prompt,
            live_mode=True,
            error=error,
        )

    return {
        "label": variant["label"],
        "title": variant["title"],
        "model": model,
        "live_mode": True,
        "system_prompt": variant["system_prompt"],
        "user_prompt": user_prompt,
        "final_text": final_text,
        "usage": _extract_usage(response),
        "error": None,
    }


def run_prompt_variant(
    client: OpenAI | None,
    settings: dict[str, Any],
    variant: dict[str, str],
    user_prompt: str,
) -> dict[str, Any]:
    return run_tool_calling_variant(client, settings, settings["model"], variant, user_prompt)
