# Non-Functional Requirements — Spécifications Non Fonctionnelles

### Performance
No formal SLA measured in this MVP. The regex-based extraction and
heuristic scoring are O(n) / O(n·m) over report length and entity count
respectively — fine at report-scale text, not benchmarked at corpus scale.

### Security
- No authentication yet (NFR-SEC-001, open item — see threat_model.md T-001).
- Evidence text passed to the LLM is explicitly wrapped and labeled as
  untrusted data in the system prompt (see `llm_service.SYSTEM_PROMPT` and
  `docs/08_security/threat_model.md`).
- Secrets (ANTHROPIC_API_KEY, JWT_SECRET) are read from environment
  variables only; never hardcoded, never logged.

### Reliability
- LLM service catches API/network failures and falls back to the mock
  path rather than raising a 500 — see `llm_service.ask_assistant`.
- Report processing is idempotent per report_id at the status-field level
  (UPLOADED → PROCESSING → PROCESSED), though re-running `process` on an
  already-processed report will currently duplicate claims — documented
  limitation, not yet guarded.

### Maintainability
- Services are isolated behind plain functions/classes
  (`nlp_service`, `hypothesis_service`, `llm_service`,
  `citation_verifier`) with no framework dependencies inside them — they
  are unit-testable without a running API or database (see test files).

### Scalability
Intentionally NOT addressed in this slice: single-process FastAPI, SQLite
by default, no queueing for report processing. Documented, not hidden.

### Observability
Minimal: an `AuditLog` table exists in the schema but nothing writes to it
yet in this slice — open item, see future_work.md.

### Reproducibility
`requirements.txt` pins exact versions; `pytest` suite is deterministic
(no reliance on live network/LLM calls to pass).
