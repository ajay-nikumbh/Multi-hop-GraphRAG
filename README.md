<div align="center">

# Multi-hop GraphRAG

**Answering biomedical drug and disease questions by walking a knowledge graph, with the path behind every answer.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Neo4j](https://img.shields.io/badge/Neo4j-5.26-018BFF?logo=neo4j&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.3-1C3C3C)
![Status](https://img.shields.io/badge/status-in%20development-orange)

</div>

> **Research demo, not medical advice.** A link in the graph between a drug and a gene is an association, not evidence that the drug treats a disease.

---

## Contents

- [About](#about)
- [How it works](#how-it-works)
- [Technology stack](#technology-stack)
- [Quick start](#quick-start)
- [Project structure](#project-structure)
- [Documentation](#documentation)
- [Build progress](#build-progress)
- [Datasets and licences](#datasets-and-licences)

---

## About

Biomedical answers are spread across many databases: disease genes in one, drug targets in another, side effects in a third. A question such as

> *"Which existing drugs could be explored for Parkinson disease, even though they are not used for it today?"*

needs all of them joined: disease → genes → drugs that target those genes, minus drugs already used for it.

This project loads **PrimeKG**, a knowledge graph of about **129,000 biomedical entities** and **4 million relationships**, into **Neo4j**. A user asks in plain English. The system finds the right starting entity, walks the graph across several hops, answers **only from what the graph returned**, and shows the path as proof. Accuracy is measured on the **STaRK-Prime** benchmark.

| Capability | How |
|---|---|
| Multi-hop questions (1 to 4 hops) | Cypher queries over a Neo4j graph |
| Exact "not" conditions and counts | Graph filters and aggregation instead of text similarity |
| No invented names | Every entity is resolved to a real node id before any query is written |
| Self-correcting queries | Validation with `EXPLAIN`, then up to 3 targeted repair attempts |
| Three retrieval modes | One-shot Cypher, hybrid search then traversal, and a hop-by-hop agent, chosen by a router |
| Verifiable answers | A grounding check, plus the query and path shown with every answer |
| Read-only online path | Read-mode sessions, banned write keywords and `EXPLAIN` checks |

---

## How it works

<p align="center">
  <img src="docs/assets/diagrams/architecture.svg" width="100%" alt="Architecture: offline build pipeline feeding a Neo4j graph, and the online question path through a router">
</p>

| Half | When it runs | Steps |
|---|---|---|
| **Offline** | Once, about 3 hours | Download → clean → load nodes and relationships → embed → build indexes |
| **Online** | Every question, target under 6 s | Route → resolve entity → retrieve → write answer → grounding check → show answer and path |

Full detail: [Architecture](docs/02.%20Project%20Documentation/02.%20Architecture.md) · [End-to-End Flow](docs/02.%20Project%20Documentation/03.%20End-to-End%20Flow.md) · [Retrieval Modes](docs/02.%20Project%20Documentation/05.%20Retrieval%20Modes.md)

---

## Technology stack

| Layer | Technology |
|---|---|
| Graph database | Neo4j 5.26 Community, in Docker |
| Retrieval | neo4j-graphrag, LangGraph |
| Language model | Azure OpenAI |
| Embeddings | BAAI/bge-base-en-v1.5, run locally (sentence-transformers) |
| API | FastAPI, Uvicorn, Pydantic |
| Interface | Streamlit |
| Evaluation | STaRK-Prime benchmark, pandas |
| Runtime | Python 3.11, uv |

Exact versions are pinned in [`requirements.txt`](requirements.txt).

---

## Quick start

### Prerequisites

| Requirement | Version | Check |
|---|---|---|
| Python | 3.11 | `python3.11 --version` |
| uv | any recent | `uv --version` |
| Docker | Docker Desktop or Engine, running | `docker info` |
| Azure OpenAI | An endpoint, key and chat deployment | — |
| Disk | About 10 GB free for data, database and models | — |

### Set up

| # | Step | Command | Time |
|:---:|---|---|---|
| 1 | Clone the repository | `git clone https://github.com/ajay-nikumbh/Multi-hop-GraphRAG.git && cd Multi-hop-GraphRAG` | Seconds |
| 2 | Install Python 3.11 | `uv python install 3.11` | ~1 min |
| 3 | Create the virtual environment | `uv venv --python 3.11 .venv && source .venv/bin/activate` | Seconds |
| 4 | Install dependencies | `uv pip install -r requirements.txt` | 5 to 10 min |
| 5 | Create your settings file | `cp .env.example .env`, then fill in the Neo4j password and Azure OpenAI values | ~2 min |

### Build and run

> These steps become available as each part is built. See [Build progress](#build-progress).

| # | Step | Command | Time |
|:---:|---|---|---|
| 6 | Start Neo4j | `docker compose up -d` | ~1 min |
| 7 | Download the data | `python -m app.ingest.download` | 10 to 20 min |
| 8 | Clean the data | `python -m app.ingest.clean` | A few minutes |
| 9 | Load nodes and relationships | `python -m app.ingest.load_nodes` then `python -m app.ingest.load_edges` | 10 to 30 min |
| 10 | Build embeddings | `python -m app.ingest.embed` | 1 to 2 h on CPU |
| 11 | Build indexes | `python -m app.ingest.indexes` | A few minutes |
| 12 | Start the API | `uvicorn app.api.main:app --reload` | Seconds |
| 13 | Start the interface | `streamlit run ui/app.py` | Seconds |
| 14 | Run the evaluation | `python -m eval.run_eval` | Varies |
| — | Run the tests | `pytest` | Seconds |

| Service | Address |
|---|---|
| Neo4j Browser | http://localhost:7474 |
| API and interactive docs | http://localhost:8000/docs |
| Chat interface | http://localhost:8501 |

---

## Project structure

```text
Multi-hop-GraphRAG/
├── app/
│   ├── config.py           settings from environment variables
│   ├── logging_setup.py    one place that configures logging
│   ├── db/                 Neo4j driver, read-only checks, hand-written queries
│   ├── ingest/             offline: download, clean, load, embed, indexes (only layer that writes)
│   ├── retrieval/          online: resolver, schema, text-to-Cypher, hybrid, agent, router
│   ├── answer/             answer generator and grounding check
│   └── api/                FastAPI app, routes, request and response models
├── eval/                   benchmark runner, metrics, few-shot examples, results
├── ui/                     Streamlit chat interface
├── scripts/                data exploration and query check scripts
├── tests/                  automated tests
├── docs/                   project documentation, explanation and decision log
├── data/                   dataset files (contents not committed)
├── neo4j/                  database files (contents not committed)
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

---

## Documentation

| Document | What you will find |
|---|---|
| [Documentation index](docs/README.md) | Every document, in reading order |
| [01. Overview](docs/02.%20Project%20Documentation/01.%20Overview.md) | The problem, users, key ideas, scope |
| [02. Architecture](docs/02.%20Project%20Documentation/02.%20Architecture.md) | Components, technology stack, code layers, read-only rule |
| [03. End-to-End Flow](docs/02.%20Project%20Documentation/03.%20End-to-End%20Flow.md) | One question from start to answer, with a worked example |
| [04. Data and Graph Model](docs/02.%20Project%20Documentation/04.%20Data%20and%20Graph%20Model.md) | PrimeKG, STaRK-Prime, labels and relationships |
| [05. Retrieval Modes](docs/02.%20Project%20Documentation/05.%20Retrieval%20Modes.md) | One-shot Cypher, hybrid search, agent, router |
| [06. Answer Generation and Safety](docs/02.%20Project%20Documentation/06.%20Answer%20Generation%20and%20Safety.md) | Answer rules, grounding check, safety measures |
| [07. Evaluation](docs/02.%20Project%20Documentation/07.%20Evaluation.md) | Metrics, baselines, test-split rule |
| [08. API Reference](docs/02.%20Project%20Documentation/08.%20API%20Reference.md) | Endpoints and fields |
| [09. Risks and Roadmap](docs/02.%20Project%20Documentation/09.%20Risks%20and%20Roadmap.md) | Risks, build plan, sources |
| [Explanation](docs/01.%20Decisions%20and%20Explanation/01.%20EXPLANATION.md) | How each part works, written as it is built |
| [Decision log](docs/01.%20Decisions%20and%20Explanation/02.%20DECISIONS.md) | Every choice, with options and reasoning |

---

## Build progress

| Phase | Scope | Status |
|---|---|:---:|
| Foundation | Documentation, decision log, project skeleton, pinned dependencies | ✅ Done |
| Configuration | Settings, logging, Neo4j in Docker, database client | ⏳ Next |
| Data | Download, explore, clean | ⬜ Planned |
| Graph | Constraints, nodes, relationships, embeddings, indexes | ⬜ Planned |
| Retrieval | Hand-written queries, resolver, schema, text-to-Cypher, hybrid, agent, router | ⬜ Planned |
| Answers | Generation and grounding check | ⬜ Planned |
| API | Endpoints and API documentation | ⬜ Planned |
| Evaluation | Benchmark runs and results | ⬜ Planned |
| Interface | Chat interface with path picture | ⬜ Planned |

---

## Datasets and licences

| Dataset | Use | Licence |
|---|---|---|
| [PrimeKG](https://github.com/mims-harvard/PrimeKG) (Harvard) | The knowledge graph | MIT |
| [STaRK-Prime](https://github.com/snap-stanford/stark) (Stanford) | Benchmark questions and answers | MIT |

**This project's licence:** not chosen yet. Until a licence is added, all rights are reserved.
