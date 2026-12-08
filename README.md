
# ARGUS
### Evidence-Aware Cyber Threat Intelligence & Analysis Platform

ARGUS is a cybersecurity intelligence platform designed to transform unstructured security reports into structured, traceable, and evidence-grounded threat intelligence.

It combines entity extraction, claim construction, hypothesis scoring, and AI-assisted analysis to help security analysts investigate potential cyber threats while maintaining a clear connection between analytical conclusions and their original evidence.

Rather than treating AI-generated outputs as facts, ARGUS incorporates evidence tracking and citation verification to improve transparency, traceability, and analytical reliability.

---

## Overview

Cyber threat intelligence investigations often involve large volumes of unstructured reports, technical indicators, and fragmented information.

ARGUS addresses this challenge through a structured analytical pipeline that:

- Ingests raw cybersecurity reports.
- Extracts threat-related entities and indicators.
- Identifies relationships and co-occurring claims.
- Stores supporting evidence with source excerpts and byte offsets.
- Generates candidate investigative hypotheses.
- Applies transparent heuristic scoring.
- Uses an LLM for evidence-informed analytical explanations.
- Verifies citations against the evidence actually provided to the model.

The objective is to support human-led cyber threat investigations, not replace analyst judgment.

## Core Capabilities

| Capability | Description |
|---|---|
| Report Ingestion | Processes raw cybersecurity report text. |
| Entity Extraction | Identifies threat actors, malware, CVEs, IP addresses, and file hashes. |
| Claim Construction | Builds preliminary claims from entity co-occurrence. |
| Evidence Tracking | Preserves source excerpts and byte offsets. |
| Hypothesis Generation | Produces candidate hypotheses based on available supporting evidence. |
| Hypothesis Scoring | Applies a transparent heuristic scoring mechanism. |
| AI-Assisted Analysis | Generates analytical explanations using an LLM or deterministic mock fallback. |
| Citation Verification | Rejects references to evidence IDs absent from the supplied context. |

## AI & Analytical Pipeline

ARGUS follows a modular processing pipeline:

```mermaid
flowchart TD
    A[Raw Cybersecurity Report] --> B[Entity Extraction]
    B --> C[Claim Construction]
    C --> D[Evidence Store]
    D --> E[Hypothesis Generation]
    E --> F[Heuristic Scoring]
    F --> G[LLM Explanation Layer]
    G --> H[Citation Verification]
    H --> I[Analyst-Facing Output]
```

### 1. Entity Extraction

The current implementation uses regex and keyword-based extraction to identify:

- Threat actors
- Malware families
- CVE identifiers
- IP addresses
- File hashes

### 2. Claim Construction

Extracted entities are used to construct preliminary claims based on their co-occurrence within report text.

Each claim retains a reference to its supporting evidence, including the relevant excerpt and byte offsets.

### 3. Hypothesis Engine

ARGUS generates candidate hypotheses and evaluates their supporting evidence using a transparent baseline heuristic:

`score = (support - contradict) / total`

The resulting score ranges from -1 to 1.

An uncertainty indicator is also calculated based on the amount of available evidence.

**Important:** This is a heuristic baseline, not a trained machine-learning attribution model or a probability of attribution. Contradicting-evidence integration is not yet implemented.

### 4. AI-Assisted Explanation

The LLM layer generates explanations using the evidence supplied in its context.

An Anthropic API integration is available when `ANTHROPIC_API_KEY` is configured. Otherwise, ARGUS uses a deterministic mock implementation.

Responses explicitly identify whether their source is `llm` or `mock`.

### 5. Citation Verification

A dedicated citation-verification component checks whether evidence identifiers referenced in an LLM-generated answer actually exist in the context provided to the model.

This provides an additional safeguard against unsupported evidence references.

---

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Backend Framework | FastAPI |
| Database ORM | SQLAlchemy |
| Database | PostgreSQL |
| AI Integration | Anthropic API |
| NLP | Regex and keyword-based extraction |
| Testing | pytest |
| Containerization | Docker and Docker Compose |

## Project Structure

```text
ARGUS/
│
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   ├── nlp_service.py
│   │   │   ├── hypothesis_service.py
│   │   │   ├── llm_service.py
│   │   │   └── citation_verifier.py
│   │   └── ...
│   │
│   ├── tests/
│   │   ├── test_citation_verifier.py
│   │   ├── test_hypothesis_service.py
│   │   ├── test_llm_service_mock.py
│   │   └── test_nlp_service.py
│   │
│   └── requirements.txt
│
├── docs/
│   ├── 01_cahier_des_charges/
│   ├── 02_requirements/
│   ├── 03_analysis/
│   ├── 04_architecture/
│   ├── 05_database/
│   ├── 06_api/
│   ├── 07_ai/
│   ├── 08_security/
│   ├── 10_testing/
│   ├── 11_deployment/
│   ├── 12_limitations/
│   └── IMPLEMENTATION_STATUS.md
│
├── docker-compose.yml
├── QUICKSTART.md
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Docker and Docker Compose
- Git
- Anthropic API key (optional)

### Installation

Clone the repository:

```bash
git clone https://github.com/maysalibi/ARGUS.git
cd ARGUS
```

Follow the setup instructions in:

```text
QUICKSTART.md
```

The project includes Docker Compose configuration for its containerized environment.

For direct backend setup, install the dependencies:

```bash
cd backend
pip install -r requirements.txt
```

Configure the required environment variables according to the project configuration.

To enable the Anthropic integration, configure:

```env
ANTHROPIC_API_KEY=your_api_key
```

Never commit real API keys or environment secrets.

### Running Tests

From the backend directory:

```bash
pytest
```

The test suite covers the core analytical services, including:

- Entity extraction
- Hypothesis scoring
- LLM mock behavior
- Citation verification

---

## Implementation Status

ARGUS is currently an MVP focused on its core analytical pipeline.

### Implemented

- Report ingestion
- Threat entity extraction
- Co-occurrence claim construction
- Evidence storage and traceability
- Incident and hypothesis generation
- Transparent hypothesis scoring
- Anthropic API integration with mock fallback
- Citation verification
- SQLAlchemy data models
- Unit tests for core business logic

### Experimental / Simplified

- Regex-based entity extraction rather than trained NER.
- Fixed-window co-occurrence rather than semantic relation extraction.
- Supporting-evidence-only hypothesis scoring.
- Structural prompt-injection mitigation that requires further adversarial testing.

### Planned Improvements

- Knowledge graph integration using Neo4j.
- Hybrid retrieval and vector search.
- Trained NLP and named entity recognition models.
- Contradicting-evidence analysis.
- Analyst review and feedback workflows.
- Authentication and authorization.
- Angular-based frontend.
- Idempotent report processing.
- Expanded adversarial and security testing.

For detailed implementation information, see [`docs/IMPLEMENTATION_STATUS.md`](docs/IMPLEMENTATION_STATUS.md).

---

## Design Principles

ARGUS is built around several important principles:

**Evidence before conclusions**  
Analytical outputs should remain connected to their original sources.

**Transparency over artificial certainty**  
Hypothesis scores must communicate their actual methodology and limitations.

**AI as an analytical layer**  
LLMs assist with explanations but do not independently establish threat attribution.

**Traceability by design**  
Evidence references and source excerpts support the review of analytical results.

**Human-led investigation**  
The platform is designed to support analysts, not automate final investigative judgments.

---

## Security & Responsible Use

ARGUS is an experimental cybersecurity intelligence research project.

- It is intended for authorized defensive cybersecurity analysis.
- Extracted indicators and generated hypotheses require independent verification.
- AI-generated explanations should not be treated as established facts.
- The current MVP does not implement authentication or authorization.
- Production deployment requires additional security controls, validation, and testing.

Do not use the current MVP to make operational attribution decisions without independent verification.

---

## Documentation

The `docs/` directory contains the project's technical documentation, including:

- Functional and non-functional requirements
- Domain model and sequence diagrams
- System architecture
- Database entity relationship diagram
- OpenAPI specification
- AI pipeline and hypothesis engine
- Security threat model
- Test plan
- Deployment documentation
- Limitations and future work

---

## Project Status

**Version:** MVP  
**Focus:** Cyber Threat Intelligence · Evidence Analysis · AI-Assisted Investigation  
**Architecture:** Modular Backend  
**Development Status:** Core analytical pipeline implemented; additional capabilities planned.

---

## Author

**Mays Alibi**

Software Engineering Student | AI & Intelligent Systems | Cybersecurity

GitHub: [@maysalibi](https://github.com/maysalibi)

---

*ARGUS — Turning cyber threat reports into traceable intelligence.*
