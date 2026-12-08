"""
ARGUS API entrypoint — MVP slice.

Covers: report ingestion + extraction (UC-002/003/004), incident +
hypothesis generation (UC-005/008), analyst assistant (UC-009).
NOT in this slice: auth/authorization (UC-001), knowledge-graph browsing
(UC-007), Neo4j integration, hybrid vector retrieval. See
docs/IMPLEMENTATION_STATUS.md for the full breakdown.
"""
from fastapi import FastAPI

from app.core.database import Base, engine
from app.api import reports, incidents, assistant

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ARGUS API",
    description="Evidence-Aware Cyber Threat Intelligence & Analysis Platform (MVP slice)",
    version="0.1.0",
)

app.include_router(reports.router)
app.include_router(incidents.router)
app.include_router(assistant.router)


@app.get("/health")
def health():
    return {"status": "ok"}
