# Documentation

Two sets of documents.

- **Decisions and explanation** are written during the build. They record how each part works, in the order it was built, and why each choice was made.
- **Project documentation** describes what the system is and how it works, for anyone reading or reviewing the project. New readers should start here, with the Overview.

---

## 01. Decisions and explanation

| # | Document | What it covers |
|:---:|---|---|
| 01 | [Explanation](01.%20Decisions%20and%20Explanation/01.%20EXPLANATION.md) | How the system works, one numbered section per build step, in plain language |
| 02 | [Decisions](01.%20Decisions%20and%20Explanation/02.%20DECISIONS.md) | Every real choice, numbered, with options, reasoning and consequences |

## 02. Project documentation

| # | Document | What it covers |
|:---:|---|---|
| 01 | [Overview](02.%20Project%20Documentation/01.%20Overview.md) | The problem, the users, key ideas, why plain RAG is not enough, scope |
| 02 | [Architecture](02.%20Project%20Documentation/02.%20Architecture.md) | Offline and online halves, components, technology stack, code layers, read-only rule |
| 03 | [End-to-End Flow](02.%20Project%20Documentation/03.%20End-to-End%20Flow.md) | One question from start to cited answer, the repair loop, a worked example |
| 04 | [Data and Graph Model](02.%20Project%20Documentation/04.%20Data%20and%20Graph%20Model.md) | PrimeKG and STaRK-Prime, labels, properties, relationships, build steps |
| 05 | [Retrieval Modes](02.%20Project%20Documentation/05.%20Retrieval%20Modes.md) | One-shot Cypher, hybrid search, the hop-by-hop agent, the router |
| 06 | [Answer Generation and Safety](02.%20Project%20Documentation/06.%20Answer%20Generation%20and%20Safety.md) | Answer rules, grounding check, safety measures |
| 07 | [Evaluation](02.%20Project%20Documentation/07.%20Evaluation.md) | Metrics, systems compared, published baselines, test-split rule |
| 08 | [API Reference](02.%20Project%20Documentation/08.%20API%20Reference.md) | Endpoints, request and response fields, status codes |
| 09 | [Risks and Roadmap](02.%20Project%20Documentation/09.%20Risks%20and%20Roadmap.md) | Risks, build plan, design questions, sources |

---

[← Back to the project README](../README.md)
