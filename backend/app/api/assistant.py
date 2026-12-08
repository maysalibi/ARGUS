from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Hypothesis, Evidence
from app.schemas.schemas import AssistantAskRequest, AssistantAskResponse
from app.services.llm_service import ask_assistant, EvidenceItem

router = APIRouter(prefix="/assistant", tags=["assistant"])


@router.post("/ask", response_model=AssistantAskResponse)
def ask(payload: AssistantAskRequest, db: Session = Depends(get_db)):
    """UC-009 — Ask Analyst Assistant. Pulls evidence linked to the incident's
    hypotheses and passes it to the LLM service (real or mock)."""
    hyps = db.query(Hypothesis).filter(Hypothesis.incident_id == payload.incident_id).all()
    ev_ids = set()
    for h in hyps:
        if h.supporting_evidence_ids:
            ev_ids.update(h.supporting_evidence_ids.split(","))
        if h.contradicting_evidence_ids:
            ev_ids.update(h.contradicting_evidence_ids.split(","))
    ev_ids.discard("")

    evidence_rows = db.query(Evidence).filter(Evidence.id.in_(ev_ids)).all() if ev_ids else []
    evidence = [EvidenceItem(id=e.id, excerpt=e.excerpt) for e in evidence_rows]

    result = ask_assistant(payload.question, evidence)
    return AssistantAskResponse(
        answer=result["answer"],
        cited_evidence_ids=result["cited_evidence_ids"],
        grounded=result["grounded"],
        source=result["source"],
    )
