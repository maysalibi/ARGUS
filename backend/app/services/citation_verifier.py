"""
Citation Verifier — guards against the LLM asserting things no evidence
supports. Runs on every LLM (or mock) answer before it reaches the analyst.

Rule: every evidence_id the model claims to cite must (a) exist in the
evidence set passed into the prompt, and (b) not be invented. This does not
verify semantic correctness of the citation, only that it is not fabricated —
semantic grounding checks are future work (docs/12_limitations/future_work.md).
"""
from typing import List, Set


def verify_citations(cited_ids: List[str], available_evidence_ids: Set[str]) -> bool:
    if not cited_ids:
        return False
    return all(cid in available_evidence_ids for cid in cited_ids)
