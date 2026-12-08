from app.services.hypothesis_service import score_hypothesis


def test_no_evidence_gives_zero_score_and_max_uncertainty():
    r = score_hypothesis(0, 0)
    assert r.score == 0.0
    assert r.uncertainty == 1.0


def test_all_supporting_evidence_gives_positive_score():
    r = score_hypothesis(4, 0)
    assert r.score == 1.0
    assert r.uncertainty < 1.0


def test_mixed_evidence_reduces_score_magnitude():
    r = score_hypothesis(3, 2)
    assert -1.0 < r.score < 1.0
