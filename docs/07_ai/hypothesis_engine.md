# Hypothesis Engine

```mermaid
flowchart TD
    Incident --> Candidate[Candidate entity]
    Candidate --> Sup[Supporting claims\nsubject_entity_id = candidate]
    Sup --> SupEv[Supporting evidence ids]
    SupEv --> Heuristic["score = (support - contradict) / total"]
    Contra[Contradicting evidence\nNOT YET POPULATED\u2014no review workflow] -.-> Heuristic
    Heuristic --> Score[score in -1..1]
    Heuristic --> Uncertainty["uncertainty = max(0.1, 1 - min(total,5)/5)"]
    Score --> Review[Analyst review]
    Uncertainty --> Review
```

**Explicit label:** this score is a **transparent baseline heuristic**, not
a machine-learned attribution confidence. It is not intended to be
presented as ground truth — see ADR-007
(`docs/architecture/decisions/ADR-007-llm-not-attribution-engine.md`).

Formula and cutoffs are implemented verbatim in
`backend/app/services/hypothesis_service.py` and covered by
`backend/tests/test_hypothesis_service.py`.
