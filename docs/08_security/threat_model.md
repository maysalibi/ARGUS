# Threat Model (STRIDE-informed) — MVP slice

| ID | Threat | Asset | Vector | Impact | Likelihood | Mitigation (status) |
|---|---|---|---|---|---|---|
| T-001 | No authentication | All API endpoints | Any network client can call the API | High | High | **Open** — not implemented in this slice; do not expose beyond localhost/trusted network |
| T-002 | Prompt injection via uploaded report text | LLM explanation layer | Malicious instructions embedded in report content | Medium | Medium | Partially mitigated: evidence is wrapped in an explicit `<evidence>` block with a system prompt instructing the model to treat it as data, not instructions (`llm_service.SYSTEM_PROMPT`). Not adversarially tested. |
| T-003 | Citation fabrication by LLM | Analyst trust in output | Model invents an evidence id not in context | High | Medium | Mitigated: `citation_verifier.verify_citations` checks every cited id against the evidence set actually passed in; `grounded=False` if it fails |
| T-004 | Secret leakage | ANTHROPIC_API_KEY, JWT_SECRET | Logged accidentally, committed to VCS | High | Low | Read from env vars only (`core/config.py`); `.env` pattern recommended, not enforced by code |
| T-005 | SQL injection | Database | Unsanitized query input | High | Low | Mitigated by using SQLAlchemy ORM query construction throughout — no raw string-interpolated SQL in this codebase |
| T-006 | Duplicate/uncontrolled report re-processing | Data integrity | Calling `/process` twice on the same report | Low | Medium | **Open** — currently duplicates claims/evidence; no idempotency guard yet |
| T-007 | Denial of service via large report text | API availability | Very large raw_text payload | Medium | Low | **Open** — no size limit enforced on `ReportCreate.raw_text` |

Not modeled (no code surface yet in this slice): graph query injection
(no Neo4j), retrieval poisoning (no retrieval/vector store implemented).
