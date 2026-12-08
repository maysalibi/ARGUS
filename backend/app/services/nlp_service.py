"""
NLP extraction service — MVP implementation.

HONEST SCOPE NOTE (see docs/IMPLEMENTATION_STATUS.md):
This is a transparent, regex/keyword-based entity extractor, NOT a trained
NER/relation-extraction model. It is deliberately simple so extraction is
auditable end-to-end. Swapping in a real NER model (e.g. spaCy or a
fine-tuned transformer) is future work (see docs/12_limitations/future_work.md)
and would slot in behind the same extract_entities() interface.
"""
import re
from dataclasses import dataclass
from typing import List


@dataclass
class ExtractedEntity:
    name: str
    type: str
    start: int
    end: int


CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b")
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
SHA256_RE = re.compile(r"\b[a-fA-F0-9]{64}\b")

# Small seed list — in a production system this would be backed by a
# maintained threat-actor / malware alias database, not a hardcoded list.
KNOWN_ACTORS = ["APT28", "APT29", "Lazarus Group", "FIN7", "Sandworm"]
KNOWN_MALWARE = ["Emotet", "Cobalt Strike", "TrickBot", "Mimikatz"]


def extract_entities(text: str) -> List[ExtractedEntity]:
    found: List[ExtractedEntity] = []

    for m in CVE_RE.finditer(text):
        found.append(ExtractedEntity(m.group(), "CVE", m.start(), m.end()))
    for m in IP_RE.finditer(text):
        found.append(ExtractedEntity(m.group(), "IPAddress", m.start(), m.end()))
    for m in SHA256_RE.finditer(text):
        found.append(ExtractedEntity(m.group(), "FileHash", m.start(), m.end()))

    for actor in KNOWN_ACTORS:
        for m in re.finditer(re.escape(actor), text, re.IGNORECASE):
            found.append(ExtractedEntity(actor, "ThreatActor", m.start(), m.end()))
    for mal in KNOWN_MALWARE:
        for m in re.finditer(re.escape(mal), text, re.IGNORECASE):
            found.append(ExtractedEntity(mal, "Malware", m.start(), m.end()))

    return found


def extract_claims(text: str, entities: List[ExtractedEntity]):
    """MVP claim builder: pairs a ThreatActor with a Malware/CVE mention if
    they co-occur within a fixed character window, and records the enclosing
    sentence as the evidence excerpt. This is a heuristic co-occurrence rule,
    not semantic relation extraction — documented as EXPERIMENTAL."""
    WINDOW = 300
    claims = []
    actors = [e for e in entities if e.type == "ThreatActor"]
    others = [e for e in entities if e.type in ("Malware", "CVE")]

    for a in actors:
        for o in others:
            if abs(a.start - o.start) <= WINDOW:
                start = max(0, min(a.start, o.start) - 40)
                end = min(len(text), max(a.end, o.end) + 40)
                excerpt = text[start:end].strip()
                relation = "uses" if o.type == "Malware" else "exploits"
                claims.append({
                    "text": f"{a.name} {relation} {o.name}",
                    "subject": a,
                    "object": o,
                    "relation_type": relation,
                    "confidence": 0.6,
                    "excerpt": excerpt,
                    "offset_start": start,
                    "offset_end": end,
                })
    return claims
