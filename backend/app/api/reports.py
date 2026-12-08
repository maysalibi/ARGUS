from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Report, Entity, Claim, Evidence, ReportStatus
from app.schemas.schemas import ReportCreate, ReportOut, EntityOut, ClaimOut
from app.services.nlp_service import extract_entities, extract_claims

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/", response_model=ReportOut)
def upload_report(payload: ReportCreate, db: Session = Depends(get_db)):
    report = Report(
        title=payload.title,
        source_url=payload.source_url,
        raw_text=payload.raw_text,
        status=ReportStatus.UPLOADED,
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


@router.post("/{report_id}/process", response_model=ReportOut)
def process_report(report_id: str, db: Session = Depends(get_db)):
    """Runs the MVP extraction pipeline: NER -> claim building -> evidence
    persistence. See docs/03_analysis/sequence_diagrams.md (SD-002)."""
    report = db.get(Report, report_id)
    if not report:
        return report
    report.status = ReportStatus.PROCESSING
    db.commit()

    entities = extract_entities(report.raw_text)
    entity_rows = {}
    for e in entities:
        row = Entity(report_id=report.id, name=e.name, type=e.type)
        db.add(row)
        db.flush()
        entity_rows[(e.name, e.start)] = row

    claims = extract_claims(report.raw_text, entities)
    for c in claims:
        subj = entity_rows.get((c["subject"].name, c["subject"].start))
        obj = entity_rows.get((c["object"].name, c["object"].start))
        claim_row = Claim(
            report_id=report.id,
            text=c["text"],
            subject_entity_id=subj.id if subj else None,
            object_entity_id=obj.id if obj else None,
            relation_type=c["relation_type"],
            confidence=c["confidence"],
        )
        db.add(claim_row)
        db.flush()
        db.add(Evidence(
            claim_id=claim_row.id,
            report_id=report.id,
            excerpt=c["excerpt"],
            offset_start=c["offset_start"],
            offset_end=c["offset_end"],
        ))

    report.status = ReportStatus.PROCESSED
    db.commit()
    db.refresh(report)
    return report


@router.get("/{report_id}/entities", response_model=list[EntityOut])
def list_entities(report_id: str, db: Session = Depends(get_db)):
    return db.query(Entity).filter(Entity.report_id == report_id).all()


@router.get("/{report_id}/claims", response_model=list[ClaimOut])
def list_claims(report_id: str, db: Session = Depends(get_db)):
    return db.query(Claim).filter(Claim.report_id == report_id).all()
