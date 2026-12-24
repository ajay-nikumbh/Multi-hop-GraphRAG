<div align="center">

# Multi-hop GraphRAG

<img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge" alt="python"/> <img src="https://img.shields.io/badge/Neo4j-5.26-018BFF?style=for-the-badge" alt="neo4j"/> <img src="https://img.shields.io/badge/FastAPI-0.168-009688?style=for-the-badge" alt="fastapi"/> <img src="https://img.shields.io/badge/React-JavaScript-0EA5E9?style=for-the-badge" alt="react"/> <img src="https://img.shields.io/badge/Status-In%20development-F59E0B?style=for-the-badge" alt="status"/>

**Answering biomedical drug and disease questions by walking a knowledge graph, with the path behind every answer.**

</div>

<p align="center"><a href="docs/README.md">Documentation</a> | <a href="docs/02.%20Project%20Documentation/02.%20Architecture.md">Architecture</a> | <a href="docs/02.%20Project%20Documentation/03.%20End-to-End%20Flow.md">End-to-End Flow</a> | <a href="docs/01.%20Decisions%20and%20Explanation/02.%20DECISIONS.md">Decision Log</a></p>

> [!WARNING]
> **Research demo, not medical advice.** A link in the graph between a drug and a gene is an association, not evidence that the drug treats a disease.

## Contents

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="38%"><img src="docs/assets/spacer.svg" width="3800" height="1" alt=""><br>Section</th><th width="54%"><img src="docs/assets/spacer.svg" width="5400" height="1" alt=""><br>Subtopics</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><a href="#about"><b>About</b></a></td><td>-</td></tr>
<tr><td align="center">02</td><td><a href="#how-it-works"><b>How It Works</b></a></td><td>-</td></tr>
<tr><td align="center">03</td><td><a href="#technology-stack"><b>Technology Stack</b></a></td><td>-</td></tr>
<tr><td align="center">04</td><td><a href="#quick-start"><b>Quick Start</b></a></td><td><a href="#prerequisites">Prerequisites</a><br><a href="#set-up">Set Up</a><br><a href="#build-and-run">Build and Run</a></td></tr>
<tr><td align="center">05</td><td><a href="#documentation"><b>Documentation</b></a></td><td>-</td></tr>
<tr><td align="center">06</td><td><a href="#build-progress"><b>Build Progress</b></a></td><td>-</td></tr>
<tr><td align="center">07</td><td><a href="#datasets-and-licences"><b>Datasets and Licences</b></a></td><td>-</td></tr>
</tbody>
</table>

## About

Biomedical answers are spread across many databases: disease genes in one, drug targets in another, side effects in a third. A question such as

> *"Which existing drugs could be explored for Parkinson disease, even though they are not used for it today?"*

needs all of them joined: disease, then genes, then drugs that target those genes, minus the drugs already used for it.

This project loads **PrimeKG**, a knowledge graph of about **129,000 biomedical entities** and **4 million relationships**, into **Neo4j**. A user asks in plain English. The system finds the right starting entity, walks the graph across several hops, answers **only from what the graph returned**, and shows the path as proof. Accuracy is measured on the **STaRK-Prime** benchmark.

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="17%"><img src="docs/assets/spacer.svg" width="1700" height="1" alt=""><br>Capability</th><th width="42%"><img src="docs/assets/spacer.svg" width="4200" height="1" alt=""><br>How it is done</th><th width="33%"><img src="docs/assets/spacer.svg" width="3300" height="1" alt=""><br>Why it matters</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Multi-hop questions (1 to 4 hops)</b></td><td>Cypher queries over a Neo4j graph</td><td>The linking gene is found even when the question never names it</td></tr>
<tr><td align="center">02</td><td><b>Exact "not" conditions and counts</b></td><td>Graph filters and aggregation</td><td>Text similarity cannot express "everything except these"</td></tr>
<tr><td align="center">03</td><td><b>No invented names</b></td><td>Every entity is resolved to a real node id before a query is written</td><td>Removes the biggest cause of empty results</td></tr>
<tr><td align="center">04</td><td><b>Self-correcting queries</b></td><td>Validation with <code>EXPLAIN</code>, then up to 3 targeted repair attempts</td><td>Errors are fixed instead of shown</td></tr>
<tr><td align="center">05</td><td><b>Three retrieval modes</b></td><td>One-shot Cypher, hybrid search then traversal, and a hop-by-hop agent, chosen by a router</td><td>Each question gets the cheapest mode that can answer it</td></tr>
<tr><td align="center">06</td><td><b>Verifiable answers</b></td><td>A grounding check, plus the query and path shown with every answer</td><td>Every statement can be checked</td></tr>
<tr><td align="center">07</td><td><b>Read-only online path</b></td><td>Read-mode sessions, banned write keywords and <code>EXPLAIN</code> checks</td><td>A generated query can never change the graph</td></tr>
</tbody>
</table>

## How It Works

<p align="center">
  <img src="docs/assets/diagrams/architecture.svg" width="100%" alt="Architecture: offline build pipeline feeding a Neo4j graph, and the online question path through a router">
</p>

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="9%"><img src="docs/assets/spacer.svg" width="900" height="1" alt=""><br>Half</th><th width="18%"><img src="docs/assets/spacer.svg" width="1800" height="1" alt=""><br>When it runs</th><th width="47%"><img src="docs/assets/spacer.svg" width="4700" height="1" alt=""><br>Steps</th><th width="18%"><img src="docs/assets/spacer.svg" width="1800" height="1" alt=""><br>Writes to the graph</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Offline</b></td><td>Once, about 3 hours</td><td>Download, clean, load nodes and relationships, embed, build indexes</td><td align="center">Yes</td></tr>
<tr><td align="center">02</td><td><b>Online</b></td><td>Every question, target under 6 s</td><td>Route, resolve entity, retrieve, write answer, grounding check, show answer and path</td><td align="center">No</td></tr>
</tbody>
</table>

## Technology Stack

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="13%"><img src="docs/assets/spacer.svg" width="1300" height="1" alt=""><br>Layer</th><th width="29%"><img src="docs/assets/spacer.svg" width="2900" height="1" alt=""><br>Technology</th><th width="50%"><img src="docs/assets/spacer.svg" width="5000" height="1" alt=""><br>Role</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Graph database</b></td><td>Neo4j 5.26 Community, in Docker</td><td>Stores the graph, the vector index and the full-text index</td></tr>
<tr><td align="center">02</td><td><b>Retrieval</b></td><td>neo4j-graphrag, LangGraph</td><td>Retrievers, the repair loop, the agent and the router</td></tr>
<tr><td align="center">03</td><td><b>Language model</b></td><td>Azure OpenAI</td><td>Writes Cypher, routes questions, writes answers</td></tr>
<tr><td align="center">04</td><td><b>Embeddings</b></td><td>BAAI/bge-base-en-v1.5, run locally</td><td>Turns names and descriptions into 768-number vectors</td></tr>
<tr><td align="center">05</td><td><b>API</b></td><td>FastAPI, Uvicorn, Pydantic</td><td>Serves <code>/ask</code> and the helper endpoints</td></tr>
<tr><td align="center">06</td><td><b>Interface</b></td><td>React (JavaScript)</td><td>Chat screen with the answer, the query and the path picture</td></tr>
<tr><td align="center">07</td><td><b>Evaluation</b></td><td>STaRK-Prime benchmark, pandas</td><td>Measures Hit@1, Hit@5, Recall@20 and MRR</td></tr>
<tr><td align="center">08</td><td><b>Runtime</b></td><td>Python 3.11, uv, Node.js</td><td>Python for the system, Node.js for the interface</td></tr>
</tbody>
</table>

Exact Python versions are pinned in [`requirements.txt`](requirements.txt).

## Quick Start

### Prerequisites

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="23%"><img src="docs/assets/spacer.svg" width="2300" height="1" alt=""><br>Requirement</th><th width="48%"><img src="docs/assets/spacer.svg" width="4800" height="1" alt=""><br>Version</th><th width="21%"><img src="docs/assets/spacer.svg" width="2100" height="1" alt=""><br>Check</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Python</b></td><td>3.11</td><td><code>python3.11 --version</code></td></tr>
<tr><td align="center">02</td><td><b>uv</b></td><td>Any recent release</td><td><code>uv --version</code></td></tr>
<tr><td align="center">03</td><td><b>Docker</b></td><td>Docker Desktop or Engine, running</td><td><code>docker info</code></td></tr>
<tr><td align="center">04</td><td><b>Node.js</b></td><td>A current LTS release, for the interface</td><td><code>node --version</code></td></tr>
<tr><td align="center">05</td><td><b>Azure OpenAI</b></td><td>An endpoint, a key and a chat deployment</td><td>Azure portal</td></tr>
<tr><td align="center">06</td><td><b>Disk space</b></td><td>About 10 GB for data, database and models</td><td><code>df -h .</code></td></tr>
</tbody>
</table>

### Set Up

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="20%"><img src="docs/assets/spacer.svg" width="2000" height="1" alt=""><br>Step</th><th width="63%"><img src="docs/assets/spacer.svg" width="6300" height="1" alt=""><br>Command</th><th width="9%"><img src="docs/assets/spacer.svg" width="900" height="1" alt=""><br>Time</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Clone the repository</b></td><td><code>git clone https://github.com/ajay-nikumbh/Multi-hop-GraphRAG.git &amp;&amp; cd Multi-hop-GraphRAG</code></td><td>Seconds</td></tr>
<tr><td align="center">02</td><td><b>Install Python 3.11</b></td><td><code>uv python install 3.11</code></td><td>About 1 min</td></tr>
<tr><td align="center">03</td><td><b>Create the virtual environment</b></td><td><code>uv venv --python 3.11 .venv &amp;&amp; source .venv/bin/activate</code></td><td>Seconds</td></tr>
<tr><td align="center">04</td><td><b>Install dependencies</b></td><td><code>uv pip install -r requirements.txt</code></td><td>5 to 10 min</td></tr>
<tr><td align="center">05</td><td><b>Create the settings file</b></td><td><code>cp .env.example .env</code>, then fill in the Neo4j password and the Azure OpenAI values</td><td>About 2 min</td></tr>
</tbody>
</table>

### Build and Run

> [!NOTE]
> These steps become available as each part is built. See the build progress table below.

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="27%"><img src="docs/assets/spacer.svg" width="2700" height="1" alt=""><br>Step</th><th width="48%"><img src="docs/assets/spacer.svg" width="4800" height="1" alt=""><br>Command</th><th width="17%"><img src="docs/assets/spacer.svg" width="1700" height="1" alt=""><br>Time</th></tr></thead>
<tbody>
<tr><td align="center">06</td><td><b>Start Neo4j</b></td><td><code>docker compose up -d</code></td><td>About 1 min</td></tr>
<tr><td align="center">07</td><td><b>Download the data</b></td><td><code>python -m app.ingest.download</code></td><td>10 to 20 min</td></tr>
<tr><td align="center">08</td><td><b>Clean the data</b></td><td><code>python -m app.ingest.clean</code></td><td>A few minutes</td></tr>
<tr><td align="center">09</td><td><b>Load nodes and relationships</b></td><td><code>python -m app.ingest.load_nodes</code> then <code>python -m app.ingest.load_edges</code></td><td>10 to 30 min</td></tr>
<tr><td align="center">10</td><td><b>Build embeddings</b></td><td><code>python -m app.ingest.embed</code></td><td>1 to 2 h on CPU</td></tr>
<tr><td align="center">11</td><td><b>Build indexes</b></td><td><code>python -m app.ingest.indexes</code></td><td>A few minutes</td></tr>
<tr><td align="center">12</td><td><b>Start the API</b></td><td><code>uvicorn app.api.main:app --reload</code></td><td>Seconds</td></tr>
<tr><td align="center">13</td><td><b>Start the interface</b></td><td><code>cd ui &amp;&amp; npm install &amp;&amp; npm run dev</code></td><td>About 1 min</td></tr>
<tr><td align="center">14</td><td><b>Run the evaluation</b></td><td><code>python -m eval.run_eval</code></td><td>Varies</td></tr>
<tr><td align="center">15</td><td><b>Run the tests</b></td><td><code>pytest</code></td><td>Seconds</td></tr>
</tbody>
</table>

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="18%"><img src="docs/assets/spacer.svg" width="1800" height="1" alt=""><br>Service</th><th width="37%"><img src="docs/assets/spacer.svg" width="3700" height="1" alt=""><br>Address</th><th width="37%"><img src="docs/assets/spacer.svg" width="3700" height="1" alt=""><br>Purpose</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Neo4j Browser</b></td><td><code>http://localhost:7474</code></td><td>Inspect the graph and run Cypher by hand</td></tr>
<tr><td align="center">02</td><td><b>API documentation</b></td><td><code>http://localhost:8000/docs</code></td><td>Try every endpoint interactively</td></tr>
<tr><td align="center">03</td><td><b>Chat interface</b></td><td>Printed by <code>npm run dev</code></td><td>Ask questions and see the paths</td></tr>
</tbody>
</table>

## Documentation

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="27%"><img src="docs/assets/spacer.svg" width="2700" height="1" alt=""><br>Document</th><th width="12%"><img src="docs/assets/spacer.svg" width="1200" height="1" alt=""><br>Group</th><th width="53%"><img src="docs/assets/spacer.svg" width="5300" height="1" alt=""><br>What you will find</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><a href="docs/README.md">Documentation index</a></td><td>Index</td><td>Every document, in reading order</td></tr>
<tr><td align="center">02</td><td><a href="docs/02.%20Project%20Documentation/01.%20Overview.md">02.01 Overview</a></td><td>Project</td><td>The problem, users, key ideas, scope</td></tr>
<tr><td align="center">03</td><td><a href="docs/02.%20Project%20Documentation/02.%20Architecture.md">02.02 Architecture</a></td><td>Project</td><td>Components, technology stack, code layers, read-only rule</td></tr>
<tr><td align="center">04</td><td><a href="docs/02.%20Project%20Documentation/03.%20End-to-End%20Flow.md">02.03 End-to-End Flow</a></td><td>Project</td><td>One question from start to answer, with a worked example</td></tr>
<tr><td align="center">05</td><td><a href="docs/02.%20Project%20Documentation/04.%20Data%20and%20Graph%20Model.md">02.04 Data and Graph Model</a></td><td>Project</td><td>PrimeKG, STaRK-Prime, labels and relationships</td></tr>
<tr><td align="center">06</td><td><a href="docs/02.%20Project%20Documentation/05.%20Retrieval%20Modes.md">02.05 Retrieval Modes</a></td><td>Project</td><td>One-shot Cypher, hybrid search, agent, router</td></tr>
<tr><td align="center">07</td><td><a href="docs/02.%20Project%20Documentation/06.%20Answer%20Generation%20and%20Safety.md">02.06 Answer Generation and Safety</a></td><td>Project</td><td>Answer rules, grounding check, safety measures</td></tr>
<tr><td align="center">08</td><td><a href="docs/02.%20Project%20Documentation/07.%20Evaluation.md">02.07 Evaluation</a></td><td>Project</td><td>Metrics, baselines, test-split rule</td></tr>
<tr><td align="center">09</td><td><a href="docs/02.%20Project%20Documentation/08.%20API%20Reference.md">02.08 API Reference</a></td><td>Project</td><td>Endpoints and fields</td></tr>
<tr><td align="center">10</td><td><a href="docs/02.%20Project%20Documentation/09.%20Risks%20and%20Roadmap.md">02.09 Risks and Roadmap</a></td><td>Project</td><td>Risks, build plan, sources</td></tr>
<tr><td align="center">11</td><td><a href="docs/01.%20Decisions%20and%20Explanation/01.%20EXPLANATION.md">01.01 Explanation</a></td><td>Build record</td><td>How each part works, written as it is built</td></tr>
<tr><td align="center">12</td><td><a href="docs/01.%20Decisions%20and%20Explanation/02.%20DECISIONS.md">01.02 Decision Log</a></td><td>Build record</td><td>Every choice, with options and reasoning</td></tr>
</tbody>
</table>

## Build Progress

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="22%"><img src="docs/assets/spacer.svg" width="2200" height="1" alt=""><br>Phase</th><th width="58%"><img src="docs/assets/spacer.svg" width="5800" height="1" alt=""><br>Scope</th><th width="12%"><img src="docs/assets/spacer.svg" width="1200" height="1" alt=""><br>Status</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Foundation</b></td><td>Documentation, decision log, project skeleton, pinned dependencies</td><td align="center">Done</td></tr>
<tr><td align="center">02</td><td><b>Configuration</b></td><td>Settings, logging, Neo4j in Docker, database client</td><td align="center">Next</td></tr>
<tr><td align="center">03</td><td><b>Data</b></td><td>Download, explore, clean</td><td align="center">Planned</td></tr>
<tr><td align="center">04</td><td><b>Graph</b></td><td>Constraints, nodes, relationships, embeddings, indexes</td><td align="center">Planned</td></tr>
<tr><td align="center">05</td><td><b>Retrieval</b></td><td>Hand-written queries, resolver, schema, text-to-Cypher, hybrid, agent, router</td><td align="center">Planned</td></tr>
<tr><td align="center">06</td><td><b>Answers</b></td><td>Generation and grounding check</td><td align="center">Planned</td></tr>
<tr><td align="center">07</td><td><b>API</b></td><td>Endpoints and API documentation</td><td align="center">Planned</td></tr>
<tr><td align="center">08</td><td><b>Evaluation</b></td><td>Benchmark runs and results</td><td align="center">Planned</td></tr>
<tr><td align="center">09</td><td><b>Interface</b></td><td>React chat interface with the path picture</td><td align="center">Planned</td></tr>
</tbody>
</table>

## Datasets and Licences

<table width="100%">
<thead><tr><th width="8%"><img src="docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="33%"><img src="docs/assets/spacer.svg" width="3300" height="1" alt=""><br>Dataset</th><th width="43%"><img src="docs/assets/spacer.svg" width="4300" height="1" alt=""><br>Use</th><th width="16%"><img src="docs/assets/spacer.svg" width="1600" height="1" alt=""><br>Licence</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><a href="https://github.com/mims-harvard/PrimeKG">PrimeKG</a> (Harvard)</td><td>The knowledge graph</td><td>MIT</td></tr>
<tr><td align="center">02</td><td><a href="https://github.com/snap-stanford/stark">STaRK-Prime</a> (Stanford)</td><td>Benchmark questions and answers</td><td>MIT</td></tr>
</tbody>
</table>

**This project's licence:** not chosen yet. Until a licence is added, all rights are reserved.

<p align="center"><a href="docs/README.md">Documentation</a> | <a href="docs/02.%20Project%20Documentation/02.%20Architecture.md">Architecture</a> | <a href="docs/02.%20Project%20Documentation/03.%20End-to-End%20Flow.md">End-to-End Flow</a> | <a href="docs/01.%20Decisions%20and%20Explanation/02.%20DECISIONS.md">Decision Log</a></p>
