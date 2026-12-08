"""
ARGUS domain model — MVP slice.

Design principle (see ADR-006, docs/architecture/decisions/ADR-006-evidence-first.md):
every derived artifact (Relationship, Hypothesis) must be traceable back to at
least one Evidence row, which itself points at a byte-offset span inside a
Report's raw text. Nothing is asserted without a citable source.
"""
import enum
import uuid
from datetime import datetime

from sqlalchemy import (
    Column, String, Text, DateTime, ForeignKey, Float, Enum, Integer, Table
)
from sqlalchemy.orm import relationship

from app.core.database import Base


def gen_id() -> str:
    return str(uuid.uuid4())


class ReportStatus(str, enum.Enum):
    UPLOADED = "UPLOADED"
    PROCESSING = "PROCESSING"
    PROCESSED = "PROCESSED"
    REVIEWED = "REVIEWED"
    FAILED = "FAILED"


class HypothesisStatus(str, enum.Enum):
    GENERATED = "GENERATED"
    UNDER_REVIEW = "UNDER_REVIEW"
    SUPPORTED = "SUPPORTED"
    WEAKENED = "WEAKENED"
    REJECTED = "REJECTED"


class Report(Base):
    __tablename__ = "reports"
    id = Column(String, primary_key=True, default=gen_id)
    title = Column(String, nullable=False)
    source_url = Column(String, nullable=True)
    raw_text = Column(Text, nullable=False)
    status = Column(Enum(ReportStatus), default=ReportStatus.UPLOADED, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    entities = relationship("Entity", back_populates="report")
    claims = relationship("Claim", back_populates="report")


class Entity(Base):
    __tablename__ = "entities"
    id = Column(String, primary_key=True, default=gen_id)
    report_id = Column(String, ForeignKey("reports.id"), nullable=False)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)   # ThreatActor, Malware, CVE, IP, Org, Country, Technique...
    aliases = Column(Text, nullable=True)   # comma-separated for MVP
    created_at = Column(DateTime, default=datetime.utcnow)

    report = relationship("Report", back_populates="entities")


class Claim(Base):
    """A single natural-language statement extracted from a report, prior to
    being turned into a structured Relationship. Always has >=1 Evidence."""
    __tablename__ = "claims"
    id = Column(String, primary_key=True, default=gen_id)
    report_id = Column(String, ForeignKey("reports.id"), nullable=False)
    text = Column(Text, nullable=False)
    subject_entity_id = Column(String, ForeignKey("entities.id"), nullable=True)
    object_entity_id = Column(String, ForeignKey("entities.id"), nullable=True)
    relation_type = Column(String, nullable=True)  # e.g. "uses", "attributed_to", "targets"
    confidence = Column(Float, default=0.5)
    created_at = Column(DateTime, default=datetime.utcnow)

    report = relationship("Report", back_populates="claims")
    evidence = relationship("Evidence", back_populates="claim")


class Evidence(Base):
    """Byte-offset span inside the source report's raw_text that backs a Claim.
    This is the provenance anchor referenced throughout the docs."""
    __tablename__ = "evidence"
    id = Column(String, primary_key=True, default=gen_id)
    claim_id = Column(String, ForeignKey("claims.id"), nullable=False)
    report_id = Column(String, ForeignKey("reports.id"), nullable=False)
    excerpt = Column(Text, nullable=False)
    offset_start = Column(Integer, nullable=False)
    offset_end = Column(Integer, nullable=False)

    claim = relationship("Claim", back_populates="evidence")


class Incident(Base):
    __tablename__ = "incidents"
    id = Column(String, primary_key=True, default=gen_id)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    hypotheses = relationship("Hypothesis", back_populates="incident")


class Hypothesis(Base):
    """Candidate attribution/explanation for an Incident.

    score is produced by a transparent, auditable heuristic
    (app/services/hypothesis_service.py) — NOT a black-box ML model.
    See docs/07_ai/hypothesis_engine.md: this is explicitly a baseline,
    not a ground-truth attribution claim.
    """
    __tablename__ = "hypotheses"
    id = Column(String, primary_key=True, default=gen_id)
    incident_id = Column(String, ForeignKey("incidents.id"), nullable=False)
    candidate_entity_id = Column(String, ForeignKey("entities.id"), nullable=False)
    supporting_evidence_ids = Column(Text, nullable=True)     # comma-separated ids, MVP
    contradicting_evidence_ids = Column(Text, nullable=True)  # comma-separated ids, MVP
    score = Column(Float, nullable=False)          # in [-1, 1], see hypothesis_service
    uncertainty = Column(Float, nullable=False)    # in [0, 1]
    status = Column(Enum(HypothesisStatus), default=HypothesisStatus.GENERATED)
    created_at = Column(DateTime, default=datetime.utcnow)

    incident = relationship("Incident", back_populates="hypotheses")


class AnalystReview(Base):
    __tablename__ = "analyst_reviews"
    id = Column(String, primary_key=True, default=gen_id)
    target_type = Column(String, nullable=False)  # "entity" | "claim" | "hypothesis"
    target_id = Column(String, nullable=False)
    reviewer = Column(String, nullable=False)
    verdict = Column(String, nullable=False)       # "confirmed" | "rejected" | "modified"
    note = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_log"
    id = Column(String, primary_key=True, default=gen_id)
    actor = Column(String, nullable=False)
    action = Column(String, nullable=False)
    target = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
