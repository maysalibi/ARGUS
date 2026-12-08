from app.services.nlp_service import extract_entities, extract_claims

SAMPLE = (
    "Researchers observed APT28 deploying Cobalt Strike beacons against "
    "targets, exploiting CVE-2023-23397 for initial access. "
    "Indicators included connections to 45.77.65.211."
)


def test_extract_entities_finds_actor_malware_cve_ip():
    ents = extract_entities(SAMPLE)
    types = {e.type for e in ents}
    names = {e.name for e in ents}
    assert "ThreatActor" in types and "APT28" in names
    assert "Malware" in types and "Cobalt Strike" in names
    assert "CVE" in types and "CVE-2023-23397" in names
    assert "IPAddress" in types and "45.77.65.211" in names


def test_extract_claims_links_actor_to_malware():
    ents = extract_entities(SAMPLE)
    claims = extract_claims(SAMPLE, ents)
    assert any(c["relation_type"] == "uses" for c in claims)
    assert all(c["offset_start"] < c["offset_end"] for c in claims)
