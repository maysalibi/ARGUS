"""
Hypothesis Engine — transparent baseline heuristic scorer.

IMPORTANT (see docs/07_ai/hypothesis_engine.md and ADR-007):
This score is NOT a machine-learned attribution confidence and must never be
presented to an analyst as ground truth. It is a simple, auditable function
of evidence counts, explicitly labeled a baseline heuristic so its behavior
can be inspected line by line. Score = (support - contradict) / total,
in [-1, 1]. Uncertainty is high whenever total evidence is low, independent
of the score's sign.
"""
from dataclasses import dataclass
from typing import List


@dataclass
class HypothesisResult:
    score: float
    uncertainty: float


def score_hypothesis(supporting_count: int, contradicting_count: int) -> HypothesisResult:
    total = supporting_count + contradicting_count
    if total == 0:
        return HypothesisResult(score=0.0, uncertainty=1.0)

    score = (supporting_count - contradicting_count) / total
    # Uncertainty shrinks as more evidence accumulates but never reaches 0
    # with fewer than 5 pieces of evidence — an explicit, documented cutoff.
    uncertainty = max(0.1, 1.0 - min(total, 5) / 5.0)
    return HypothesisResult(score=round(score, 3), uncertainty=round(uncertainty, 3))
