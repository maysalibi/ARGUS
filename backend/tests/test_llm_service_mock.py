from app.services.llm_service import ask_assistant, EvidenceItem


def test_mock_path_used_without_api_key(monkeypatch):
    monkeypatch.setattr("app.services.llm_service.ANTHROPIC_API_KEY", "")
    result = ask_assistant("Who is behind this?", [EvidenceItem(id="e1", excerpt="APT28 used Cobalt Strike.")])
    assert result["source"] == "mock"
    assert "e1" in result["cited_evidence_ids"]
    assert result["grounded"] is True
