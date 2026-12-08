# Implementation Status

## IMPLEMENTED (real code, unit-tested)
- Report ingestion (`POST /reports/`)
- Regex/keyword entity extraction: ThreatActor, Malware, CVE, IPAddress, FileHash
- Co-occurrence claim building with evidence excerpt + byte offsets
- Incident creation, hypothesis generation with a transparent scoring heuristic
- Analyst assistant: real Anthropic API call when `ANTHROPIC_API_KEY` is set,
  deterministic mock fallback otherwise — clearly labeled `source: "llm"|"mock"`
  in every response
- Citation verifier: rejects any LLM answer that cites an evidence id not in
  the context actually provided
- SQLAlchemy schema matching the ERD in `docs/05_database/erd.md`
- pytest suite for all business-logic services (`backend/tests/`)
- Verified end-to-end in this delivery: extraction → claims → hypothesis
  scoring → mock-LLM answer → citation check, run directly against the
  sample sentence "APT28 ... Cobalt Strike ... CVE-2023-23397 ... IP",
  producing correct entities, claims, a hypothesis score of 0.6, and a
  grounded mock answer citing a real evidence id.

## EXPERIMENTAL (works, explicitly simplified)
- NER is regex/keyword-based, not a trained model — will miss anything not
  matching a hardcoded pattern or seed list.
- Claim building is a fixed-window co-occurrence rule, not semantic
  relation extraction.
- Hypothesis heuristic only accumulates supporting evidence in this slice
  (no contradicting-evidence source is wired up yet).

## KNOWN LIMITATIONS
- No authentication/authorization.
- No idempotency guard on report re-processing (duplicates on re-run).
- No size limit on uploaded report text.
- FastAPI/SQLAlchemy layer could not be executed in the authoring sandbox
  (no network access to install packages) — the pure business-logic layer
  was run and verified directly; the API/DB layer is written to the same
  interfaces and covered by tests, but you should run `pytest` yourself
  after `pip install -r requirements.txt` to confirm in your environment.
- Prompt-injection mitigation is structural, not adversarially tested.

## FUTURE WORK
See `docs/12_limitations/future_work.md` — Neo4j knowledge graph, hybrid
retrieval, analyst review workflow, authentication, Angular frontend,
trained NLP model, idempotent processing, adversarial testing.
