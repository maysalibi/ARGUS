# ADR-007 — Why the LLM is not the attribution engine
**Context:** It would be simpler to ask an LLM to directly output an
attribution confidence score. This conflates fluency with evidential
support and is exactly the failure mode ARGUS is meant to counter (§4).
**Decision:** Attribution scoring is a deterministic, inspectable heuristic
(`hypothesis_service.score_hypothesis`) with a documented formula. The LLM
is used only downstream, to explain a hypothesis in natural language, and
its output is programmatically checked for citation fabrication
(`citation_verifier`) before being shown to an analyst.
**Alternatives:** LLM-scored attribution — rejected for this project's
stated goal of auditability.
**Consequences:** The heuristic is intentionally simple/limited (see
limitations.md) — that's a deliberate trade against opacity, not an
oversight.
