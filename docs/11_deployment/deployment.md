# Deployment

Two supported paths, both documented in `QUICKSTART.md` at the repo root:
1. Local dev: `uvicorn` + SQLite, zero external services.
2. `docker compose up`: FastAPI + PostgreSQL (Neo4j service block present
   but commented out — not consumed by any code yet).

No CI/CD pipeline is included in this slice.
