# Test Plan

## Strategy
Business logic (`nlp_service`, `hypothesis_service`, `citation_verifier`,
`llm_service`) is designed to have zero FastAPI/SQLAlchemy imports, so it
is unit-tested directly with plain `pytest`, without a running server or
database — verified in this environment (no network) by running the
extraction → scoring → citation → mock-LLM pipeline directly; see the
sample run in the delivery notes.

## Test catalogue (implemented)

| ID | File | Covers |
|---|---|---|
| TC-001 | test_nlp_service.py | Entity extraction (actor/malware/CVE/IP) from sample text |
| TC-002 | test_nlp_service.py | Claim building links actor to malware with valid offsets |
| TC-003 | test_hypothesis_service.py | Zero evidence → score 0, uncertainty 1.0 |
| TC-004 | test_hypothesis_service.py | All-supporting evidence → score 1.0 |
| TC-005 | test_hypothesis_service.py | Mixed evidence → score strictly between -1 and 1 |
| TC-006 | test_citation_verifier.py | Empty citations → not grounded |
| TC-007 | test_citation_verifier.py | Valid citation → grounded |
| TC-008 | test_citation_verifier.py | Fabricated citation → not grounded |
| TC-SEC-001 | test_llm_service_mock.py | No API key → mock path used, citations still verified |

## Not yet implemented
- API-level integration tests (would need `httpx.AsyncClient` + a running
  app + fastapi/sqlalchemy installed — not installable in the authoring
  sandbox due to no network access; the test files exist and are written
  to run once `pip install -r requirements.txt` succeeds in a normal
  environment).
- End-to-end tests against a real Anthropic API call.
- Adversarial prompt-injection test corpus (T-002 above is documented but
  not automated).
