from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Iterable

import numpy as np
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

try:
    import tiktoken
except ImportError:  # pragma: no cover - optional dependency in ad-hoc environments
    tiktoken = None

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_OPENAI_BASE_URL = "https://api.openai.com/v1"
DEFAULT_OPENAI_MODEL = "gpt-5-mini"
DEFAULT_OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_OPENROUTER_MODEL = "openai/gpt-oss-120b"
DEFAULT_NEO4J_URI = "bolt://localhost:7687"
DEFAULT_NEO4J_USERNAME = "neo4j"
DEFAULT_NEO4J_DATABASE = "neo4j"
DOCKER_COMPOSE_FILE = PROJECT_ROOT / "docker-compose.neo4j.yml"
TOKEN_PATTERN = re.compile(r"[0-9A-Za-z가-힣]+")


def load_local_env() -> None:
    # Prefer a single local .env for the lab, but keep optional override files compatible.
    for env_path in (".env.shared", ".env.local", ".env"):
        load_dotenv(PROJECT_ROOT / env_path, override=False)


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
    if not settings["api_key"]:
        return None
    return OpenAI(api_key=settings["api_key"], base_url=settings["base_url"])


def get_neo4j_settings() -> dict[str, Any]:
    load_local_env()
    return {
        "uri": os.getenv("NEO4J_URI", DEFAULT_NEO4J_URI),
        "username": os.getenv("NEO4J_USERNAME", DEFAULT_NEO4J_USERNAME),
        "password": os.getenv("NEO4J_PASSWORD"),
        "database": os.getenv("NEO4J_DATABASE", DEFAULT_NEO4J_DATABASE),
        "enabled": os.getenv("NEO4J_ENABLED", "false").lower() in {"1", "true", "yes", "on"},
    }


def _get_env_file_path() -> Path:
    for candidate in (PROJECT_ROOT / ".env", PROJECT_ROOT / ".env.local", PROJECT_ROOT / ".env.example"):
        if candidate.exists():
            return candidate
    return PROJECT_ROOT / ".env.example"


def _run_docker_compose(args: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    docker_path = shutil.which("docker")
    if docker_path is None:
        raise RuntimeError("docker executable not found on PATH")

    command = [
        docker_path,
        "compose",
        "-f",
        str(DOCKER_COMPOSE_FILE),
        "--env-file",
        str(_get_env_file_path()),
        *args,
    ]
    result = subprocess.run(command, cwd=PROJECT_ROOT, text=True, capture_output=True)
    if check and result.returncode != 0:
        raise RuntimeError(
            "docker compose command failed\n"
            f"command: {' '.join(command)}\n"
            f"stdout:\n{result.stdout}\n"
            f"stderr:\n{result.stderr}"
        )
    return result


def wait_for_local_neo4j(timeout_seconds: int = 60, poll_interval: float = 2.0) -> dict[str, Any]:
    from neo4j import GraphDatabase

    settings = get_neo4j_settings()
    deadline = time.time() + timeout_seconds
    last_error: str | None = None

    while time.time() < deadline:
        try:
            driver = GraphDatabase.driver(settings["uri"], auth=(settings["username"], settings["password"]))
            with driver.session(database=settings["database"]) as session:
                session.run("RETURN 1 AS ok").single()
            driver.close()
            return {
                "ready": True,
                "uri": settings["uri"],
                "database": settings["database"],
                "wait_seconds": timeout_seconds,
            }
        except Exception as exc:  # pragma: no cover - depends on local docker runtime
            last_error = str(exc)
            time.sleep(poll_interval)

    return {
        "ready": False,
        "uri": settings["uri"],
        "database": settings["database"],
        "wait_seconds": timeout_seconds,
        "last_error": last_error,
    }


def start_local_neo4j(reset: bool = False, wait: bool = True, timeout_seconds: int = 60) -> dict[str, Any]:
    if reset:
        _run_docker_compose(["down", "--volumes", "--remove-orphans"], check=True)

    _run_docker_compose(["up", "-d"], check=True)
    status = {
        "started": True,
        "compose_file": str(DOCKER_COMPOSE_FILE),
        "env_file": str(_get_env_file_path()),
        "settings": get_neo4j_settings(),
    }
    if wait:
        status["healthcheck"] = wait_for_local_neo4j(timeout_seconds=timeout_seconds)
    return status


def stop_local_neo4j(remove_volumes: bool = False) -> dict[str, Any]:
    args = ["down", "--remove-orphans"]
    if remove_volumes:
        args.append("--volumes")
    result = _run_docker_compose(args, check=True)
    return {
        "stopped": True,
        "removed_volumes": remove_volumes,
        "stdout": result.stdout.strip(),
    }


def reset_local_neo4j(timeout_seconds: int = 60) -> dict[str, Any]:
    return start_local_neo4j(reset=True, wait=True, timeout_seconds=timeout_seconds)


def local_neo4j_compose_ps() -> str:
    result = _run_docker_compose(["ps"], check=True)
    return result.stdout.strip()


def pretty_json(value: Any) -> str:
    def _default(obj: Any) -> Any:
        if hasattr(obj, "model_dump"):
            return obj.model_dump()
        if isinstance(obj, Path):
            return str(obj)
        return str(obj)

    return json.dumps(value, ensure_ascii=False, indent=2, default=_default)


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_lab1_mini_corpus() -> list[dict[str, Any]]:
    return load_json(DATA_DIR / "lab1_mini_corpus.json")


def load_lab1_dataframe() -> pd.DataFrame:
    return pd.DataFrame(load_lab1_mini_corpus())


def load_asteria_bundle() -> dict[str, Any]:
    return load_json(DATA_DIR / "asteria_corpus.json")


def load_asteria_documents() -> list[dict[str, Any]]:
    return load_asteria_bundle()["documents"]


def load_asteria_chunks() -> list[dict[str, Any]]:
    return load_asteria_bundle()["chunks"]


def load_asteria_chunks_df() -> pd.DataFrame:
    return pd.DataFrame(load_asteria_chunks())


def load_lab2_gold_queries() -> list[dict[str, Any]]:
    return load_json(DATA_DIR / "lab2_gold_queries.json")


def load_lab2_queries_df() -> pd.DataFrame:
    return pd.DataFrame(load_lab2_gold_queries())


def load_memory_dialogues() -> dict[str, Any]:
    return load_json(DATA_DIR / "memory_dialogues.json")


def load_graph_seed_triples() -> dict[str, Any]:
    return load_json(DATA_DIR / "graph_seed_triples.json")


def load_document_ops_demo() -> dict[str, Any]:
    return load_json(DATA_DIR / "document_ops_demo.json")


def simple_tokenize(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(text.lower())


def build_posting_lists(records: Iterable[dict[str, Any]], text_key: str = "text", id_key: str = "id") -> dict[str, list[str]]:
    posting_lists: dict[str, list[str]] = {}
    for record in records:
        seen: set[str] = set()
        for token in simple_tokenize(record[text_key]):
            if token in seen:
                continue
            posting_lists.setdefault(token, []).append(record[id_key])
            seen.add(token)
    return posting_lists


def preview_sparse_entries(vectorizer: Any, matrix: Any, row_index: int, top_n: int = 12) -> list[tuple[str, float]]:
    row = matrix[row_index]
    feature_names = vectorizer.get_feature_names_out()
    indices = row.indices.tolist()
    values = row.data.tolist()
    pairs = [(feature_names[index], float(value)) for index, value in zip(indices, values, strict=False)]
    return sorted(pairs, key=lambda item: item[1], reverse=True)[:top_n]


def cosine_topk(query_vector: np.ndarray, corpus_matrix: np.ndarray, ids: list[str], k: int = 5) -> list[tuple[str, float]]:
    query = np.asarray(query_vector, dtype=float).reshape(1, -1)
    corpus = np.asarray(corpus_matrix, dtype=float)
    query_norm = np.linalg.norm(query, axis=1, keepdims=True)
    corpus_norm = np.linalg.norm(corpus, axis=1, keepdims=True)
    scores = (corpus @ query.T).reshape(-1) / np.clip((corpus_norm.reshape(-1) * query_norm.reshape(-1)[0]), 1e-12, None)
    ranked = sorted(zip(ids, scores.tolist(), strict=False), key=lambda item: item[1], reverse=True)
    return [(doc_id, float(score)) for doc_id, score in ranked[:k]]


def compute_hit_at_k(candidate_ids: list[str], gold_ids: list[str], k: int) -> int:
    top_k = set(candidate_ids[:k])
    return int(any(gold_id in top_k for gold_id in gold_ids))


def compute_recall_at_k(candidate_ids: list[str], gold_ids: list[str], k: int) -> float:
    if not gold_ids:
        return 0.0
    top_k = set(candidate_ids[:k])
    matched = sum(1 for gold_id in gold_ids if gold_id in top_k)
    return matched / len(gold_ids)


def estimate_token_count(text: str, model: str = DEFAULT_OPENAI_MODEL) -> int:
    if tiktoken is None:
        return len(text.split())

    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")
    return len(encoding.encode(text))


def naive_chunk_text(text: str, chunk_size: int = 180, overlap: int = 30) -> list[str]:
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")

    text = re.sub(r"\s+", " ", text).strip()
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunks.append(text[start:end].strip())
        if end == len(text):
            break
        start = end - overlap
    return chunks


def join_context_blocks(chunks: Iterable[dict[str, Any]], text_key: str = "text") -> str:
    blocks = []
    for chunk in chunks:
        heading = f"[{chunk.get('chunk_id', chunk.get('id', 'unknown'))}] {chunk.get('title', chunk.get('section', ''))}".strip()
        blocks.append(f"{heading}\n{chunk[text_key]}")
    return "\n\n".join(blocks)


def render_trace_frame(steps: list[dict[str, Any]]) -> pd.DataFrame:
    return pd.DataFrame(steps)


load_local_env()
