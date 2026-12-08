# Entity Relationship Diagram

Matches `backend/app/models/domain.py` exactly.

```mermaid
erDiagram
    REPORTS ||--o{ ENTITIES : contains
    REPORTS ||--o{ CLAIMS : contains
    CLAIMS ||--o{ EVIDENCE : "backed by"
    ENTITIES ||--o{ CLAIMS : "subject/object"
    INCIDENTS ||--o{ HYPOTHESES : has
    ENTITIES ||--o{ HYPOTHESES : "candidate for"

    REPORTS {
        string id PK
        string title
        string source_url
        text raw_text
        enum status
        datetime created_at
    }
    ENTITIES {
        string id PK
        string report_id FK
        string name
        string type
        text aliases
    }
    CLAIMS {
        string id PK
        string report_id FK
        text text
        string subject_entity_id FK
        string object_entity_id FK
        string relation_type
        float confidence
    }
    EVIDENCE {
        string id PK
        string claim_id FK
        string report_id FK
        text excerpt
        int offset_start
        int offset_end
    }
    INCIDENTS {
        string id PK
        string name
        text description
    }
    HYPOTHESES {
        string id PK
        string incident_id FK
        string candidate_entity_id FK
        float score
        float uncertainty
        enum status
    }
    ANALYST_REVIEWS {
        string id PK
        string target_type
        string target_id
        string verdict
    }
    AUDIT_LOG {
        string id PK
        string actor
        string action
    }
```

`ANALYST_REVIEWS` and `AUDIT_LOG` exist as tables but have no writers yet
in this slice (see functional_requirements.md, FR-009 and the
Observability note in non_functional_requirements.md).
