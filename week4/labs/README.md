# Week 4 Labs

Week 4 수업용 representation / vanilla RAG / agentic RAG / Graph RAG 실습 프로젝트입니다.

이번 주 실습은 하나의 축으로 정리됩니다.

> 무엇을 어떤 방식으로 선택해서 context로 다시 넣을 것인가

## 포함된 실습

- `notebooks/01_sparse_word2vec_bert_representation.ipynb`
  Sparse keyword, Word2Vec, BERT sentence embedding을 같은 mini corpus 위에서 비교하고, 하단부에서 `top-k -> rerank -> rerank failure`까지 짧게 이어 봅니다.
- `notebooks/02_vanilla_rag_real_report.ipynb`
  SEC에 공개된 실제 장문 보고서를 가져와서 `raw document -> chunking -> retrieve once -> answer once` 흐름으로 vanilla RAG를 구현합니다.
- `notebooks/03_agentic_rag_with_agents_sdk.ipynb`
  Asteria corpus 위에서 Agent SDK + OpenRouter로 `search -> open -> re-search` loop를 실행하는 agentic RAG를 보여줍니다.
- `notebooks/04_graph_rag_relational_retrieval.ipynb`
  ontology, seed triples, Cypher, graph retrieval을 relation-heavy query 중심으로 다룹니다. 이 notebook은 Neo4j 기반 GraphRAG 실습입니다.
- `notebooks/05_demo_retriever_friendly_documents.ipynb`
  강사 demo용으로 문서 포맷, chunking, metadata, mini eval, ops 관점을 짧게 보여줍니다.

## 설계 원칙

- Lab 1의 main flow는 작고 통제된 corpus를 사용합니다.
- Lab 3~5는 같은 fictional enterprise corpus인 `Asteria Corp`를 공유합니다.
- 모든 랩은 성공 사례 1개와 실패 사례 1개를 반드시 설명하도록 셀 구조를 잡았습니다.

## 프로젝트 구조

```text
week4/labs
    ├── README.md
    ├── pyproject.toml
    ├── lab_utils.py
    ├── data
    │   ├── README.md
    │   ├── lab1_mini_corpus.json
    │   ├── public_report_demo.json
    │   ├── asteria_corpus.json
    │   ├── agentic_rag_cases.json
    │   ├── memory_dialogues.json
    │   ├── graph_seed_triples.json
    │   └── document_ops_demo.json
└── notebooks
    ├── 01_sparse_word2vec_bert_representation.ipynb
    ├── 02_vanilla_rag_real_report.ipynb
    ├── 03_agentic_rag_with_agents_sdk.ipynb
    ├── 04_graph_rag_relational_retrieval.ipynb
    └── 05_demo_retriever_friendly_documents.ipynb
```

## 빠른 시작

```bash
uv sync --project week4/labs
cp week4/labs/.env.example week4/labs/.env
uv run --project week4/labs jupyter lab
```

Jupyter를 띄운 뒤에는 아래 순서를 권장합니다.

1. `01_sparse_word2vec_bert_representation.ipynb`
2. `02_vanilla_rag_real_report.ipynb`
3. `03_agentic_rag_with_agents_sdk.ipynb`
4. `04_graph_rag_relational_retrieval.ipynb`
5. `05_demo_retriever_friendly_documents.ipynb`

## 환경 변수

week4는 lab답게 local-first로 구성하는 쪽을 권장합니다.

- `.env` 하나만 두고 진행합니다.
- Neo4j는 `docker compose`로 바로 띄웁니다.
- fake corpus만 다루므로 로컬 학습용 비밀번호를 써도 충분합니다.

```dotenv
OPENAI_API_KEY=
OPENAI_MODEL=gpt-5-mini
OPENROUTER_API_KEY=
OPENROUTER_MODEL=openai/gpt-oss-120b

NEO4J_ENABLED=true
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=neo4j_lab_password
NEO4J_DATABASE=neo4j
NEO4J_AUTH=neo4j/neo4j_lab_password
NEO4J_HTTP_PORT=7474
NEO4J_BOLT_PORT=7687
```

실행 흐름은 아래처럼 두면 된다.

1. `.env.example`를 `.env`로 복사한다.
2. `uv run --project week4/labs jupyter lab`로 notebook을 연다.
3. Graph RAG notebook 또는 helper 셀에서 Python으로 Neo4j를 띄운다.
4. 실습 종료 후 Python으로 내려서 정리한다.

Neo4j를 쓰지 않는 사람은 `NEO4J_ENABLED=false`로 두고 notebook preview만 보면 된다.

## Python에서 Neo4j 관리하기

직접 `docker compose`를 치는 대신 notebook 안에서 아래 helper를 쓰는 쪽을 권장합니다.

```python
from lab_utils import start_local_neo4j, stop_local_neo4j, reset_local_neo4j, local_neo4j_compose_ps

start_local_neo4j()
print(local_neo4j_compose_ps())
```

fresh start가 필요하면:

```python
reset_local_neo4j()
```

실습 종료 후 컨테이너만 내리려면:

```python
stop_local_neo4j()
```

데이터까지 완전히 지우고 종료하려면:

```python
stop_local_neo4j(remove_volumes=True)
```

CLI를 직접 쓰고 싶을 때만 fallback으로 아래를 사용하면 됩니다.

```bash
docker compose -f week4/labs/docker-compose.neo4j.yml --env-file week4/labs/.env up -d
docker compose -f week4/labs/docker-compose.neo4j.yml --env-file week4/labs/.env down --volumes
```

## 이 스캐폴드에 이미 들어간 것

- Lab 1용 한국어 mini corpus
- Lab 3~5에서 공유하는 `Asteria Corp` fictional enterprise corpus
- memory session, graph seed triple, document-ops demo data
- PRD를 따라간 셀 단위 notebook skeleton

## 이 스캐폴드에서 직접 채워야 하는 것

- 실제 수업 환경에 맞춘 model name 조정
- Lab 3 agentic RAG loop의 최종 구현 디테일
- Lab 4 Neo4j 인스턴스 연결 여부와 실제 적재 실행
- Lab 5 mini eval rubric의 수업 버전 확정
