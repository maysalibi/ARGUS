# Domain Model — Analyse

```mermaid
classDiagram
    class Report {
        +id: str
        +title: str
        +raw_text: str
        +status: ReportStatus
    }
    class Entity {
        +id: str
        +name: str
        +type: str
    }
    class Claim {
        +id: str
        +text: str
        +relation_type: str
        +confidence: float
    }
    class Evidence {
        +id: str
        +excerpt: str
        +offset_start: int
        +offset_end: int
    }
    class Incident {
        +id: str
        +name: str
    }
    class Hypothesis {
        +id: str
        +score: float
        +uncertainty: float
        +status: HypothesisStatus
    }
    class AnalystReview {
        +target_type: str
        +verdict: str
    }

    Report "1" --> "*" Entity
    Report "1" --> "*" Claim
    Claim "1" --> "*" Evidence
    Entity "1" --> "*" Claim : subject/object
    Incident "1" --> "*" Hypothesis
    Hypothesis --> Entity : candidate
    AnalystReview ..> Claim : reviews
    AnalystReview ..> Hypothesis : reviews
```

This matches `backend/app/models/domain.py` exactly — see that file for
field-level detail and inline design-rationale comments.
