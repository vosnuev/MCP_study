from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"


def load_local_env() -> None:
    for env_path in (".env.shared", ".env.local", ".env"):
        load_dotenv(PROJECT_ROOT / env_path, override=False)


def pretty_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2, default=str)
