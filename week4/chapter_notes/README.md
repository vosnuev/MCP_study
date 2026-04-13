# Week 4 Chapter Notes

Week 4 자료는 `overview -> prerequisite -> core chapters -> appendix -> labs` 순서로 읽는 것이 가장 자연스럽습니다.  
핵심 주제는 `RAG / GraphRAG / Memory Layer`이고, 전체를 **context engineering**이라는 축으로 묶습니다.

## 읽기 순서

### 0. 전체 개요
- Week 4의 큰 서사, 읽기 순서, 반복해서 강조할 핵심 문장을 먼저 잡는 문서입니다.
- 파일: [week4_overview_context_engineering.md](./week4_overview_context_engineering.md)

### Prerequisite. 데이터베이스 / 임베딩 / 벡터 인덱스 기본기
- RAG를 이해하려면 `문서를 어디에 저장하고`, `무엇으로 찾고`, `왜 빠르게 찾을 수 있는지`를 알아야 합니다.
- SQL, NoSQL, index, graph DB, embedding, cosine similarity, vector DB, vector index를 한 흐름으로 묶어 둔 수업 전 읽기 자료입니다.
- `database_base` 탭 그룹에 있던 YouTube 레퍼런스 링크도 문서 하단에 같이 정리해 두었습니다.
- 파일: [prerequisite_database_and_embedding_basics_for_rag.md](./prerequisite_database_and_embedding_basics_for_rag.md)

## Core Chapters

### Ch1. 왜 retrieval이 필요해졌는가
- REALM과 RAG가 어떤 문제의식에서 나왔는지, 왜 external knowledge access가 필요해졌는지를 설명합니다.
- 파일: [week4_ch01_why_retrieval.md](./week4_ch01_why_retrieval.md)

### Ch2. Vanilla RAG baseline
- indexing, retrieval, rerank, augmentation, generation까지 baseline 파이프라인을 구조적으로 설명합니다.
- 파일: [week4_ch02_vanilla_rag_baseline.md](./week4_ch02_vanilla_rag_baseline.md)

### Ch3. failure surface와 long context 신화
- retrieval miss, top-k trade-off, long context 한계, relevance selection 문제를 정리합니다.
- 파일: [week4_ch03_rag_failures_long_context.md](./week4_ch03_rag_failures_long_context.md)

### Ch4. Static RAG에서 Agentic RAG로
- Self-RAG, CRAG, Adaptive-RAG를 retrieval policy의 진화로 묶어 설명합니다.
- 파일: [week4_ch04_agentic_rag_evolution.md](./week4_ch04_agentic_rag_evolution.md)

### Ch5. Microsoft GraphRAG
- 문서 코퍼스를 knowledge graph와 community summary로 구조화하는 Microsoft framing을 다룹니다.
- 파일: [week4_ch05_microsoft_graphrag.md](./week4_ch05_microsoft_graphrag.md)

### Ch6. Neo4j GraphRAG / Text2Cypher
- graph DB, traversal, Text2Cypher, relation-aware retrieval과 tooling 관점을 다룹니다.
- 파일: [week4_ch06_neo4j_graphrag_text2cypher.md](./week4_ch06_neo4j_graphrag_text2cypher.md)

### Ch7. 데이터베이스 관점
- SQL / document / vector / graph를 query pattern과 저장 구조 기준으로 비교합니다.
- 파일: [week4_ch07_database_views_for_rag.md](./week4_ch07_database_views_for_rag.md)

### Ch8. Memory layer
- short-term / long-term / semantic / episodic / procedural memory와 write policy를 설명합니다.
- 파일: [week4_ch08_memory_layer_policies.md](./week4_ch08_memory_layer_policies.md)

## Appendix

### Appendix A. 문서 포맷과 parsing
- HWP, PDF, 표, markdown, metadata 같은 ingestion 이전 단계 이슈를 정리합니다.
- 파일: [week4_appendix_a_document_format_and_parsing.md](./week4_appendix_a_document_format_and_parsing.md)

### Appendix B. 최근 동향 / 평가 / 논문 스냅샷
- agentic orchestration, multimodal RAG, evaluation 흐름을 짧게 정리합니다.
- 파일: [week4_appendix_b_recent_rag_trends.md](./week4_appendix_b_recent_rag_trends.md)

## 연결 자료

### Weekly overview
- 노션 상단 공지용으로 만든 주간 overview입니다.
- 파일: [../week4_rag_memory_weekly_overview_notion.md](../week4_rag_memory_weekly_overview_notion.md)

### Labs
- Chapter note와 연결되는 hands-on notebook 세트입니다.
- 디렉토리: [../labs](../labs)

## 메모
- 이 chapter notes는 [week4_rag_memory_learning_materials_design.md](../slide_generation/week4_rag_memory_learning_materials_design.md)를 기준으로 실제 본문형 자료로 확장한 것입니다.
- prerequisite note는 브라우저의 `database_base` 탭 그룹에 있던 자료를 바탕으로 정리했습니다.
