# Limitations

- Entity/relation extraction is regex/keyword-based, not a trained NLP
  model — will miss paraphrased or novel entity mentions.
- Hypothesis scoring only ever accumulates *supporting* evidence in this
  slice; contradicting evidence requires the analyst-review workflow,
  which is not implemented (FR-009 open).
- No authentication — must not be exposed on an untrusted network.
- No knowledge graph (Neo4j) or vector/hybrid retrieval — FR-005 open.
- Re-processing a report is not idempotent (duplicates claims/evidence).
- Prompt-injection mitigation is structural (data/instruction separation
  in the prompt) but not adversarially tested.
