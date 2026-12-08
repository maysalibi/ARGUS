# ADR-001 — Why FastAPI
**Context:** Need a Python API framework with automatic OpenAPI generation
and native Pydantic validation, matching the requirement for a formal API
specification (§25).
**Decision:** FastAPI.
**Alternatives:** Flask (no built-in validation/OpenAPI), Django REST
Framework (heavier than needed for this slice).
**Consequences:** Free `/docs` Swagger UI; Pydantic schemas double as
request/response validation and documentation source of truth.
