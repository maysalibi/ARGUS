# ADR-002 — Why PostgreSQL (target), SQLite (dev default)
**Context:** Need a relational store for reports/entities/claims/evidence
with strong consistency guarantees; also need zero-setup local dev.
**Decision:** SQLAlchemy models portable across both; PostgreSQL for
docker-compose deployment, SQLite as the default `DATABASE_URL` for local
development so `QUICKSTART.md` Option A needs no external service.
**Alternatives:** MongoDB — rejected; the domain model here is relational
(clear foreign keys, join-heavy queries), not document-shaped.
**Consequences:** Must avoid PostgreSQL-only SQL features in application
code to keep SQLite dev parity; enforced by using only SQLAlchemy ORM
constructs (see threat_model.md T-005).
