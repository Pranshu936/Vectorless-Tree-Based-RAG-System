

# 🌳 TreeRAG Pro

### A Production-Grade Vectorless Tree-Based RAG System

TreeRAG Pro is a **multi-tenant, secure, vectorless Retrieval-Augmented Generation (RAG) backend** built with:

* 🌩 Neon (Serverless PostgreSQL)
* ⚡ FastAPI (Async)
* 🧠 Tree-based document indexing
* 🔎 PostgreSQL Full-Text Search
* 🔄 RAG-Fusion (Reciprocal Rank Fusion)
* 🎯 LLM-based re-ranking
* 📊 Retrieval & faithfulness evaluation
* 🔐 Prompt injection & tenant security

This system avoids embeddings entirely and relies on:

* Hierarchical document structure
* Lexical ranking
* Intelligent navigation

---

# 🏗 Architecture Overview

```
User Query
    ↓
Input Validation + Prompt Guard
    ↓
Query Analysis
    ↓
Query Rewriting (RAG-Fusion)
    ↓
Tree Navigation (LLM-guided)
    ↓
Postgres Full-Text Search
    ↓
Rank Fusion
    ↓
Optional LLM Re-Ranking
    ↓
Evidence Aggregation
    ↓
Answer Generation (Grounded)
    ↓
Confidence Scoring
    ↓
Query Logging
```

---

# 📁 Project Structure

```
app/
 ├── api/
 ├── core/
 ├── models/
 ├── schemas/
 ├── ingestion/
 ├── tree_index/
 ├── retrieval/
 ├── reasoning/
 ├── security/
 ├── evaluation/
 ├── services/
scripts/
run.py
requirements.txt
README.md
```

---

# 📂 app/core/

## config.py

Defines environment-driven configuration.

**Main Fields:**

* `DATABASE_URL`
* `TOP_K`
* `MAX_TREE_DEPTH`
* `ENABLE_RAG_FUSION`
* `OPENAI_API_KEY`

---

## database.py

Sets up:

* Async SQLAlchemy engine
* Session factory
* `get_db()` dependency
* `init_db()` connection check

---

## logging.py

Centralized structured logging setup.

Functions:

* `setup_logging()`
* `get_logger(name)`

---

## exceptions.py

Custom structured exceptions:

* `AppException`
* `DatabaseException`
* `RetrievalException`
* `SecurityException`
* `ValidationException`
* `NotFoundException`

---

# 📂 app/models/

Database ORM models.

## tenant.py

Represents a logical workspace.

Fields:

* id
* name
* is_active
* timestamps

---

## document.py

Stores documents.

Fields:

* id
* tenant_id
* title
* description
* content
* tree_structure
* is_active

---

## tree_node.py

Represents hierarchical sections.

Fields:

* id
* document_id
* parent_id
* level
* order_index
* content

Supports unlimited nesting.

---

## query_log.py

Stores RAG query history.

Fields:

* tenant_id
* query_text
* retrieved_node_ids
* answer
* confidence_score
* latency

---

# 📂 app/schemas/

Pydantic request/response models.

## document_schema.py

* `DocumentCreate`
* `DocumentUpdate`
* `DocumentResponse`

---

## query_schema.py

* `QueryRequest`
* `QueryOptions`

---

## response_schema.py

* `QueryResponse`
* `RetrievedNodeInfo`
* `ErrorResponse`

---

## tree_schema.py

* `TreeNodeSchema`
* `TreeSelectionResponse`

Recursive tree representation.

---

# 📂 app/ingestion/

Document ingestion pipeline.

## cleaner.py

Cleans raw text.

Functions:

* normalize unicode
* remove control chars
* normalize whitespace
* remove excessive newlines

---

## parser.py

Extracts hierarchical sections.

Supports:

* Markdown headings
* Numbered headings

Functions:

* `parse(content)`
* `_infer_level()`

---

## metadata_extractor.py

Extracts:

* top keywords
* document type
* section count

---

# 📂 app/tree_index/

Tree-based document indexing.

## tree_builder.py

Builds parent-child relationships.

Functions:

* `build_and_store()`
* `fetch_tree()`

Uses stack-based hierarchy construction.

---

## tree_serializer.py

Converts flat DB rows → nested tree.

Function:

* `build_nested_tree()`

---

## tree_navigator.py

LLM-guided structural navigation.

Functions:

* `select_relevant_nodes()`
* `_prune_tree()`
* `_build_prompt()`

---

## tree_utils.py

Utility functions:

* `flatten_tree()`
* `find_node()`
* `extract_subtree()`
* `get_max_depth()`

---

# 📂 app/retrieval/

Lexical retrieval engine.

## bm25.py

Pure Python BM25 implementation.

Functions:

* `score()`
* `top_k()`

---

## postgres_search.py

Uses PostgreSQL FTS:

* `to_tsvector`
* `plainto_tsquery`
* `ts_rank`

Function:

* `search()`

---

## rank_fusion.py

Implements Reciprocal Rank Fusion.

Function:

* `fuse()`

---

## reranker.py

LLM-based semantic re-ranking.

Function:

* `rerank()`

---

# 📂 app/reasoning/

Answer reasoning pipeline.

## query_analyzer.py

Extracts:

* keywords
* intent
* complexity

Function:

* `analyze()`

---

## query_rewriter.py

Generates query variations.

Functions:

* `rewrite()`
* `_rule_based_variations()`
* `_llm_rewrite()`

---

## evidence_aggregator.py

Combines retrieved content.

Functions:

* `aggregate()`
* `deduplicate()`

---

## answer_generator.py

Generates grounded answers.

Function:

* `generate()`

Enforces strict JSON output.

---

## confidence.py

Computes system-level confidence.

Function:

* `compute()`

Combines:

* retrieval strength
* evidence count
* LLM confidence

---

# 📂 app/security/

Security layer.

## prompt_guard.py

Detects injection attempts.

Function:

* `validate()`

---

## access_control.py

Tenant & resource isolation.

Functions:

* `validate_tenant_exists()`
* `validate_document_access()`
* `validate_node_access()`

---

## input_validator.py

Validates runtime overrides.

Functions:

* `validate_query()`
* `validate_options()`

---

## audit_logger.py

Structured event logging.

Functions:

* `log_query()`
* `log_prompt_block()`
* `log_access_violation()`
* `log_validation_failure()`

---

# 📂 app/evaluation/

Evaluation suite.

## precision.py

* `precision_at_k()`
* `precision()`

---

## recall.py

* `recall_at_k()`
* `recall()`

---

## mrr.py

* `reciprocal_rank()`
* `mean_reciprocal_rank()`

---

## ndcg.py

* `dcg()`
* `idcg()`
* `ndcg_at_k()`

---

## faithfulness.py

Detects hallucination risk.

Functions:

* `lexical_faithfulness()`
* `hallucination_flag()`

---

## evaluator.py

Unified evaluation pipeline.

Functions:

* `evaluate_single_query()`
* `evaluate_multiple_queries()`

---

# 📂 app/services/

## ingestion_service.py

Orchestrates full ingestion.

Function:

* `ingest_document()`

---

## rag_service.py

Full RAG orchestration.

Function:

* `run()`

Handles:

* security
* navigation
* retrieval
* fusion
* reranking
* answering
* confidence
* logging

---

# 📂 app/api/

## document_routes.py

* POST `/documents`

---

## query_routes.py

* POST `/query`

---

## admin_routes.py

* GET `/admin/query-logs`
* GET `/admin/stats`
* POST `/admin/reindex/{document_id}`

---

## health.py

* GET `/health`
* GET `/ready`

---

# 📂 scripts/

## create_tables.py

Creates DB schema.

---

## reindex.py

Rebuilds tree nodes.

---

## seed_data.py

Creates test tenant + sample documents.

---

# 🚀 Setup

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Configure `.env`

```
DATABASE_URL=postgresql+asyncpg://...
OPENAI_API_KEY=...
```

### 3️⃣ Create tables

```
python scripts/create_tables.py
```

### 4️⃣ Seed data

```
python scripts/seed_data.py
```

### 5️⃣ Run server

```
python run.py
```

Visit:

```
http://127.0.0.1:8000/docs
```

---

# 🔐 Security Features

* Multi-tenant isolation
* Prompt injection detection
* Input validation
* Structured audit logging
* Soft deletes
* DB-level tenant filtering

---

# 📊 Evaluation Support

Supports:

* Precision@K
* Recall@K
* MRR
* NDCG
* Faithfulness score

---

# 🌩 Neon Optimization

Run in Neon:

```sql
CREATE INDEX idx_tree_nodes_fts
ON tree_nodes
USING GIN (to_tsvector('english', content));
```

---

# 🧠 Why Vectorless?

TreeRAG Pro avoids embeddings and instead uses:

* Structured hierarchy
* Lexical ranking
* Fusion strategies
* Intelligent reasoning

This makes it:

* Cheaper
* Deterministic
* Easier to debug
* Transparent






