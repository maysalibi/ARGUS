from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class ReportCreate(BaseModel):
    title: str
    source_url: Optional[str] = None
    raw_text: str


class ReportOut(BaseModel):
    id: str
    title: str
    source_url: Optional[str]
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class EntityOut(BaseModel):
    id: str
    name: str
    type: str
    aliases: Optional[str]

    class Config:
        from_attributes = True


class ClaimOut(BaseModel):
    id: str
    text: str
    relation_type: Optional[str]
    confidence: float
    subject_entity_id: Optional[str]
    object_entity_id: Optional[str]

    class Config:
        from_attributes = True


class EvidenceOut(BaseModel):
    id: str
    excerpt: str
    offset_start: int
    offset_end: int

    class Config:
        from_attributes = True


class IncidentCreate(BaseModel):
    name: str
    description: Optional[str] = None


class IncidentOut(BaseModel):
    id: str
    name: str
    description: Optional[str]

    class Config:
        from_attributes = True


class HypothesisOut(BaseModel):
    id: str
    incident_id: str
    candidate_entity_id: str
    score: float
    uncertainty: float
    status: str
    supporting_evidence_ids: Optional[str]
    contradicting_evidence_ids: Optional[str]

    class Config:
        from_attributes = True


class AssistantAskRequest(BaseModel):
    incident_id: str
    question: str


class AssistantAskResponse(BaseModel):
    answer: str
    cited_evidence_ids: List[str]
    grounded: bool
    source: str  # "llm" | "mock"
