# Architecture

## High-level (this slice)

```mermaid
flowchart TD
    A[Analyst / curl / Swagger UI] --> B[FastAPI app.main]
    B --> C[reports router]
    B --> D[incidents router]
    B --> E[assistant router]
    C --> F[nlp_service]
    D --> G[hypothesis_service]
    E --> H[llm_service]
    H --> I[citation_verifier]
    H -.optional network.-> J[Anthropic API]
    C --> K[(SQLite / PostgreSQL)]
    D --> K
    E --> K
```

## Target architecture (documented, not yet implemented)

The Cahier des Charges' original vision includes an Angular frontend, a
Neo4j knowledge graph, and hybrid vector+keyword+graph retrieval. These are
real, intended parts of ARGUS's design but are **not** in this code
delivery — see `docs/12_limitations/future_work.md`. Committing them to
diagrams without matching code would violate this project's own evidence-
first principle, so this document only diagrams what exists in
`backend/app/`.

## Layering rule

Business logic (`nlp_service`, `hypothesis_service`, `llm_service`,
`citation_verifier`) has zero imports from FastAPI or SQLAlchemy — it is
plain Python, unit-testable in isolation (proven by
`backend/tests/test_*.py`, which import only these modules). The API layer
(`app/api/*.py`) is a thin adapter that wires HTTP requests to these
functions and to the database session.
