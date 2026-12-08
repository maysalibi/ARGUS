from app.services.citation_verifier import verify_citations


def test_empty_citations_is_not_grounded():
    assert verify_citations([], {"e1", "e2"}) is False


def test_valid_citations_pass():
    assert verify_citations(["e1"], {"e1", "e2"}) is True


def test_fabricated_citation_fails():
    assert verify_citations(["e1", "e99"], {"e1", "e2"}) is False
