# ARGUS
### Evidence-Aware Cyber Threat Intelligence & Analysis Platform
## Cahier des Charges — Spécifications Techniques

| | |
|---|---|
| Version | 0.1.0 (MVP slice) |
| Date | 2026-09-26 |
| Author | [Your name] |
| Status | In development — scoped MVP, not production |
| Supervisor | [Placeholder — institution not specified] |

---

## Note on scope of this version

This document describes a **deliberately scoped MVP slice** of ARGUS, built
end-to-end (requirements → code → tests → docs) so that every diagram and
requirement below corresponds to something that actually exists in
`backend/`. It intentionally does **not** yet cover: authentication/RBAC,
the Neo4j knowledge graph, hybrid vector retrieval, the Angular frontend, or
a trained NLP model. Each of these is named explicitly where relevant and
tracked in `docs/12_limitations/future_work.md` — nothing here claims more
than what is implemented.

---

## 1. Executive Summary — Résumé Exécutif

Cyber threat intelligence (CTI) is produced faster than analysts can read
it: vendor blogs, incident write-ups and advisories describe overlapping
actors, malware and techniques in free text, with no shared structure and
no easy way to trace a conclusion back to its source. Two failure modes
follow: analysts either re-derive the same connections manually across
reports, or they lean on an LLM to summarize, and the LLM's fluent output
is trusted without being checked against the source text.

ARGUS addresses the second failure mode specifically: it is an
**evidence-first** platform. Every entity, relationship and hypothesis it
produces is required to point back to a byte-offset span in a source
report. The LLM component (`app/services/llm_service.py`) is not the
attribution engine — it is a natural-language explanation layer that is
required to cite evidence IDs, and every citation is programmatically
checked (`citation_verifier.py`) before it reaches an analyst.

Target users are CTI analysts and researchers evaluating LLM grounding
techniques (see personas, §8). The technical contribution of this MVP is
not a novel model but a **transparent pipeline**: regex/heuristic
extraction → auditable evidence store → a scoring heuristic that is
explicitly labeled as a baseline, not a black-box confidence value → an
LLM explanation layer that cannot silently fabricate a citation.

## 2. Context and Problem Statement — Contexte et Problématique

- CTI reporting volume has grown faster than analyst capacity to read it.
- Reports are unstructured prose; the same actor/malware/CVE facts are
  repeated, paraphrased or contradicted across sources.
- Manually reconstructing "which report said what, and where" is slow and
  error-prone.
- LLM summarization alone reintroduces the original problem in a new
  form: fluent, unsourced claims that are hard to audit.
- This MVP does not claim to solve attribution — it demonstrates a
  provenance-preserving pipeline that keeps a human analyst in the loop.

## 3. Objectives — Objectifs

**General objective:** demonstrate an evidence-preserving pipeline from raw
CTI text to an analyst-facing, citation-checked explanation.

**Specific objectives (this slice):**
- Ingest a CTI report as raw text (FR-001)
- Extract entities with byte-offset provenance (FR-002)
- Build claims linking entities, each backed by an evidence excerpt (FR-003/FR-004)
- Score attribution hypotheses with a transparent, inspectable heuristic (FR-006)
- Generate an LLM explanation that must cite existing evidence IDs, verified before delivery (FR-008)

## 4. Scope — Périmètre

**In scope (implemented):** report ingestion, regex/heuristic entity &
claim extraction, evidence provenance storage, incident + hypothesis
scoring, LLM-or-mock analyst assistant with citation verification, SQLite/
PostgreSQL persistence, automated tests for the above.

**Out of scope (this slice; see future_work.md):** authentication/RBAC,
Neo4j knowledge graph, hybrid vector+keyword+graph retrieval, Angular
frontend/UI, trained NLP models, offensive operations, real-world
operational attribution, classified intelligence.

## 5. Stakeholders — Parties Prenantes

| Role | Interest |
|---|---|
| Analyst | Investigates incidents, reviews extracted claims and hypotheses |
| Researcher | Evaluates extraction quality and LLM grounding behavior |
| Administrator | Not implemented in this slice (no auth/user model yet) |
| Developer | Extends services behind the documented interfaces |

## 6. Personas

**CTI Analyst** — wants to upload a report, see what was extracted, ask the
assistant a grounded question about an incident, and trust that every
answer traces to real text.

**Researcher** — wants to inspect the hypothesis heuristic's exact formula
and the citation verifier's exact rule, to reason about their limitations.

## 7. Functional Requirements — see `docs/02_requirements/functional_requirements.md`

## 8. Non-Functional Requirements — see `docs/02_requirements/non_functional_requirements.md`

## 9. Architecture — see `docs/04_architecture/architecture.md`

## 10. Database — see `docs/05_database/erd.md`

## 11. AI Architecture — see `docs/07_ai/ai_architecture.md` and `hypothesis_engine.md`

## 12. Security — see `docs/08_security/threat_model.md`

## 13. Testing — see `docs/10_testing/test_plan.md`

## 14. Deployment — see `docs/11_deployment/deployment.md`, `QUICKSTART.md`

## 15. Limitations & Future Work — see `docs/12_limitations/`

## Glossary

| Term | Meaning |
|---|---|
| CTI | Cyber Threat Intelligence |
| IOC | Indicator of Compromise |
| TTP | Tactics, Techniques and Procedures |
| RAG | Retrieval-Augmented Generation |
| NER | Named Entity Recognition |
| CVE | Common Vulnerabilities and Exposures |
