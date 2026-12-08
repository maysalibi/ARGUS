# Sequence Diagrams

## SD-001 / SD-002 — Report ingestion + NLP extraction
(implemented: `POST /reports/`, `POST /reports/{id}/process`)

```mermaid
sequenceDiagram
    participant A as Analyst
    participant API as FastAPI
    participant NLP as nlp_service
    participant DB as Database

    A->>API: POST /reports/ {title, raw_text}
    API->>DB: insert Report(status=UPLOADED)
    API-->>A: ReportOut

    A->>API: POST /reports/{id}/process
    API->>DB: status = PROCESSING
    API->>NLP: extract_entities(raw_text)
    NLP-->>API: [ExtractedEntity]
    API->>DB: insert Entity rows
    API->>NLP: extract_claims(raw_text, entities)
    NLP-->>API: [claim dicts w/ excerpt+offsets]
    API->>DB: insert Claim + Evidence rows
    API->>DB: status = PROCESSED
    API-->>A: ReportOut(status=PROCESSED)
```

## SD-003 / SD-004 — Hypothesis generation + LLM explanation
(implemented: `POST /incidents/{id}/hypotheses/{entity_id}`, `POST /assistant/ask`)

```mermaid
sequenceDiagram
    participant A as Analyst
    participant API as FastAPI
    participant HE as hypothesis_service
    participant LLM as llm_service
    participant CV as citation_verifier
    participant DB as Database

    A->>API: POST /incidents/{id}/hypotheses/{entity_id}
    API->>DB: query Claims where subject=entity_id
    API->>HE: score_hypothesis(support, contradict)
    HE-->>API: {score, uncertainty}
    API->>DB: insert Hypothesis
    API-->>A: HypothesisOut

    A->>API: POST /assistant/ask {incident_id, question}
    API->>DB: collect Evidence linked to incident's hypotheses
    API->>LLM: ask_assistant(question, evidence)
    LLM->>LLM: call Anthropic API (or mock if no key/network)
    LLM->>CV: verify_citations(cited_ids, available_ids)
    CV-->>LLM: grounded: bool
    LLM-->>API: {answer, cited_evidence_ids, grounded, source}
    API-->>A: AssistantAskResponse
```

Not modeled in this slice: SD-005 (analyst feedback loop) — the
`AnalystReview` table exists but no route writes to it yet.
