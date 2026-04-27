from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from dotenv import dotenv_values

PROJECT_ROOT = Path(__file__).resolve().parent


def load_local_env() -> None:
    for env_path in (".env.shared", ".env.local", ".env"):
        path = PROJECT_ROOT / env_path
        if not path.exists():
            continue

        for key, value in dotenv_values(path).items():
            if value is None:
                continue
            if not os.environ.get(key):
                os.environ[key] = value


def pretty_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2, default=str)
