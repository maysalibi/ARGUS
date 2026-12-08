# AI Pipeline Architecture

```mermaid
flowchart TD
    Doc[Raw report text] --> Regex[Regex/keyword NER\nnlp_service.extract_entities]
    Regex --> Claims[Co-occurrence claim builder\nnlp_service.extract_claims]
    Claims --> Ev[Evidence store\nexcerpt + byte offsets]
    Ev --> Score[Hypothesis heuristic\nhypothesis_service.score_hypothesis]
    Score --> Explain[LLM explanation layer\nllm_service.ask_assistant]
    Explain --> Verify[Citation verifier\ncitation_verifier.verify_citations]
    Verify --> Out[Analyst-facing answer\n+ grounded: bool]
```

Each stage above is a real function in `backend/app/services/`, not an
aspirational box. Two stages from the original ARGUS vision —
**embedding/vector store** and **knowledge-graph retrieval** — are
intentionally absent here; see `docs/12_limitations/future_work.md`. This
diagram does not show them because they don't exist in the code yet.
