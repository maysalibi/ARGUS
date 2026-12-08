# Future Work

- FR-KG-001: integrate Neo4j; migrate Entity/Claim relationships into
  graph edges; add a `/graph` query API.
- FR-005: hybrid retrieval — keyword (Postgres full-text) + vector
  (pgvector embeddings) + graph traversal, merged and ranked.
- FR-009: analyst review workflow — endpoints to confirm/reject/modify
  claims and hypotheses, writing to `AnalystReview` and populating
  `Hypothesis.contradicting_evidence_ids`.
- FR-010: authentication (JWT already scaffolded in `core/config.py` but
  unused) + role-based access (analyst/admin/researcher).
- Replace regex NER with a trained model behind the same
  `extract_entities()` interface.
- Idempotent report reprocessing (guard against duplicate claims).
- Adversarial prompt-injection test corpus + red-team pass.
- Angular frontend implementing the navigation map / wireframes.
