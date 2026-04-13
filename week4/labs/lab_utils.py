from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from html import unescape
from pathlib import Path
from typing import Any, Iterable
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from openai import AsyncOpenAI, OpenAI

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
DEFAULT_HTTP_USER_AGENT = "Week4LabDemo/1.0 contact@example.com"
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


def build_async_openai_client() -> AsyncOpenAI | None:
    settings = get_openai_settings()
    if not settings["api_key"]:
        return None
    return AsyncOpenAI(api_key=settings["api_key"], base_url=settings["base_url"])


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

def load_memory_dialogues() -> dict[str, Any]:
    return load_json(DATA_DIR / "memory_dialogues.json")


def load_graph_seed_triples() -> dict[str, Any]:
    return load_json(DATA_DIR / "graph_seed_triples.json")


def load_document_ops_demo() -> dict[str, Any]:
    return load_json(DATA_DIR / "document_ops_demo.json")


def load_public_report_demo() -> dict[str, Any]:
    return load_json(DATA_DIR / "public_report_demo.json")


def load_agentic_rag_cases() -> list[dict[str, Any]]:
    return load_json(DATA_DIR / "agentic_rag_cases.json")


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


def fetch_html(url: str, timeout_seconds: int = 30) -> str:
    request = Request(
        url,
        headers={
            "User-Agent": os.getenv("LAB_HTTP_USER_AGENT", DEFAULT_HTTP_USER_AGENT),
            "Accept-Language": "en-US,en;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
    )
    with urlopen(request, timeout=timeout_seconds) as response:
        content_type = response.headers.get("Content-Type", "")
        if "html" not in content_type and "xml" not in content_type:
            raise ValueError(f"expected HTML/XML response, got {content_type or 'unknown'}")
        return response.read().decode("utf-8", errors="ignore")


def _normalize_text_lines(raw_text: str) -> list[str]:
    lines: list[str] = []
    for raw_line in raw_text.splitlines():
        line = re.sub(r"\s+", " ", unescape(raw_line)).strip()
        if not line or line == "* * *":
            continue
        if re.fullmatch(r"\d+", line):
            continue
        if re.fullmatch(r".+\|\s*\d+", line):
            continue
        lines.append(line)
    return lines


def extract_sec_filing_items(html: str, min_section_chars: int = 400) -> list[dict[str, Any]]:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()

    lines = _normalize_text_lines(soup.get_text("\n"))
    part_i_indices = [idx for idx, line in enumerate(lines) if line.upper() == "PART I"]
    start_index = part_i_indices[1] if len(part_i_indices) > 1 else (part_i_indices[0] if part_i_indices else 0)
    lines = lines[start_index:]

    part_pattern = re.compile(r"^PART [IVX]+$", re.IGNORECASE)
    item_pattern = re.compile(r"^(ITEM \d+[A-Z]?\.?)(?:\s+(.*))?$", re.IGNORECASE)
    sections: list[dict[str, Any]] = []
    current_part = ""
    current_item = ""
    current_title = ""
    buffer: list[str] = []

    def flush_section() -> None:
        if not current_item:
            return
        body = "\n".join(buffer).strip()
        if len(body) < min_section_chars:
            return
        heading = f"{current_item} {current_title}".strip()
        sections.append(
            {
                "part": current_part,
                "item": current_item,
                "heading": heading,
                "text": body,
                "char_count": len(body),
            }
        )

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if part_pattern.fullmatch(line):
            current_part = line
            idx += 1
            continue

        match = item_pattern.match(line)
        if match:
            flush_section()
            current_item = match.group(1).rstrip(".")
            current_title = (match.group(2) or "").strip()
            buffer = []
            if not current_title and idx + 1 < len(lines):
                next_line = lines[idx + 1]
                if not part_pattern.fullmatch(next_line) and not item_pattern.match(next_line) and not re.fullmatch(r"\d+", next_line):
                    current_title = next_line
                    idx += 1
            idx += 1
            continue

        if current_item:
            buffer.append(line)
        idx += 1

    flush_section()

    deduped: dict[str, dict[str, Any]] = {}
    for section in sections:
        existing = deduped.get(section["item"])
        if existing is None or section["char_count"] > existing["char_count"]:
            deduped[section["item"]] = section
    return list(deduped.values())


def build_section_chunks(
    sections: Iterable[dict[str, Any]],
    chunk_size: int = 1200,
    overlap: int = 150,
) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    for section_index, section in enumerate(sections, start=1):
        for chunk_index, chunk_text in enumerate(naive_chunk_text(section["text"], chunk_size=chunk_size, overlap=overlap), start=1):
            chunks.append(
                {
                    "chunk_id": f"sec_{section_index:02d}_{chunk_index:02d}",
                    "section_key": section["item"],
                    "part": section["part"],
                    "section": section["heading"],
                    "title": section["heading"],
                    "text": chunk_text,
                    "char_count": len(chunk_text),
                }
            )
    return chunks


def rank_bm25_chunks(query: str, chunks: list[dict[str, Any]], k: int = 5) -> list[dict[str, Any]]:
    from rank_bm25 import BM25Okapi

    bm25 = BM25Okapi([simple_tokenize(chunk["text"]) for chunk in chunks])
    scores = bm25.get_scores(simple_tokenize(query))
    ranked = sorted(zip(chunks, scores.tolist(), strict=False), key=lambda item: item[1], reverse=True)[:k]
    results: list[dict[str, Any]] = []
    for rank, (chunk, score) in enumerate(ranked, start=1):
        row = dict(chunk)
        row["rank"] = rank
        row["score"] = float(score)
        results.append(row)
    return results


def join_context_blocks(chunks: Iterable[dict[str, Any]], text_key: str = "text") -> str:
    blocks = []
    for chunk in chunks:
        heading = f"[{chunk.get('chunk_id', chunk.get('id', 'unknown'))}] {chunk.get('title', chunk.get('section', ''))}".strip()
        blocks.append(f"{heading}\n{chunk[text_key]}")
    return "\n\n".join(blocks)


def render_trace_frame(steps: list[dict[str, Any]]) -> pd.DataFrame:
    return pd.DataFrame(steps)


load_local_env()
