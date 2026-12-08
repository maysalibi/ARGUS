from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Incident, Hypothesis, Entity, Evidence, Claim, HypothesisStatus
from app.schemas.schemas import IncidentCreate, IncidentOut, HypothesisOut
from app.services.hypothesis_service import score_hypothesis

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.post("/", response_model=IncidentOut)
def create_incident(payload: IncidentCreate, db: Session = Depends(get_db)):
    incident = Incident(name=payload.name, description=payload.description)
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return incident


@router.post("/{incident_id}/hypotheses/{candidate_entity_id}", response_model=HypothesisOut)
def generate_hypothesis(incident_id: str, candidate_entity_id: str, db: Session = Depends(get_db)):
    """MVP hypothesis generation: pulls every Claim linking the candidate
    entity to this incident's evidence pool (via co-occurring claims) and
    scores it with the transparent heuristic. See SD-003 / SD-004."""
    incident = db.get(Incident, incident_id)
    candidate = db.get(Entity, candidate_entity_id)
    if not incident or not candidate:
        raise HTTPException(404, "incident or entity not found")

    # MVP: "supporting" = claims where the candidate is the subject entity;
    # "contradicting" = explicitly flagged analyst reviews (not modeled yet
    # in this slice, so contradicting_count is 0 until UC-011/UC-012 land).
    supporting = db.query(Claim).filter(Claim.subject_entity_id == candidate_entity_id).all()
    supporting_ev_ids = []
    for c in supporting:
        for ev in db.query(Evidence).filter(Evidence.claim_id == c.id).all():
            supporting_ev_ids.append(ev.id)

    result = score_hypothesis(len(supporting_ev_ids), 0)
    hyp = Hypothesis(
        incident_id=incident_id,
        candidate_entity_id=candidate_entity_id,
        supporting_evidence_ids=",".join(supporting_ev_ids),
        contradicting_evidence_ids="",
        score=result.score,
        uncertainty=result.uncertainty,
        status=HypothesisStatus.GENERATED,
    )
    db.add(hyp)
    db.commit()
    db.refresh(hyp)
    return hyp


@router.get("/{incident_id}/hypotheses", response_model=list[HypothesisOut])
def list_hypotheses(incident_id: str, db: Session = Depends(get_db)):
    return db.query(Hypothesis).filter(Hypothesis.incident_id == incident_id).all()
