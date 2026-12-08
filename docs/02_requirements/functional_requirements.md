# Functional Requirements — Spécifications Fonctionnelles

| ID | Requirement | Priority | Actor | Status |
|---|---|---|---|---|
| FR-001 | Upload a CTI report as raw text | High | Analyst | Implemented (`POST /reports/`) |
| FR-002 | Extract entities (actor/malware/CVE/IP/hash) with offsets | High | System | Implemented (`nlp_service.extract_entities`) |
| FR-003 | Build claims linking co-occurring entities | High | System | Implemented (`nlp_service.extract_claims`) |
| FR-004 | Preserve evidence provenance (excerpt + offsets) per claim | Critical | System | Implemented (`Evidence` model) |
| FR-005 | Search evidence semantically | High | Analyst | **Not implemented** — MVP has no retrieval endpoint; see future_work.md |
| FR-006 | Generate a candidate hypothesis with a transparent score | High | System | Implemented (`POST /incidents/{id}/hypotheses/{entity_id}`) |
| FR-007 | Display contradicting evidence | High | System | **Partially implemented** — schema supports it; nothing yet populates contradicting_evidence_ids (no review workflow in this slice) |
| FR-008 | Generate an LLM explanation with verified citations | High | System | Implemented (`llm_service.ask_assistant` + `citation_verifier`) |
| FR-009 | Review AI extraction (confirm/reject/modify) | High | Analyst | **Not implemented** — `AnalystReview` model exists, no API route yet |
| FR-010 | Authenticate | High | Analyst | **Not implemented** in this slice |

Every "Implemented" row traces to a real file and a passing test — see
`docs/02_requirements/requirements_traceability.md` is intentionally
merged into this table rather than duplicated in a separate matrix, to
avoid two documents drifting out of sync for a slice this small.
