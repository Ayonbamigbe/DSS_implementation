from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app.models import Programme, Faculty, Institution, PolicyVersion, PolicyStatus
from backend.app.schemas.programme import ProgrammeBase, ProgrammeDetailOut, AdmissionRuleOut, RuleConditionOut

router = APIRouter()


@router.get("", response_model=List[ProgrammeBase])
def list_programmes(
    institution_id: Optional[int] = Query(None, description="Filter by institution ID"),
    faculty_id: Optional[int] = Query(None, description="Filter by faculty ID"),
    search: Optional[str] = Query(None, description="Search by programme name"),
    db: Session = Depends(get_db),
):
    query = (
        db.query(Programme, Faculty, Institution)
        .join(Faculty, Programme.faculty_id == Faculty.id)
        .join(Institution, Faculty.institution_id == Institution.id)
    )

    if institution_id:
        query = query.filter(Faculty.institution_id == institution_id)
    if faculty_id:
        query = query.filter(Programme.faculty_id == faculty_id)
    if search:
        query = query.filter(Programme.name.ilike(f"%{search}%"))

    results = []
    for prog, fac, inst in query.order_by(Programme.name).all():
        # Get active cutoff from rules if exists
        active_pv = (
            db.query(PolicyVersion)
            .filter(
                PolicyVersion.programme_id == prog.id,
                PolicyVersion.status == PolicyStatus.ACTIVE,
            )
            .first()
        )
        min_score = 180
        if active_pv:
            for r in active_pv.rules:
                if r.rule_type.value == "UTME_SCORE" and r.conditions:
                    min_score = r.conditions[0].target_value.get("min_score", 180)

        results.append(
            ProgrammeBase(
                id=prog.id,
                name=prog.name,
                degree_awarded=prog.degree_awarded,
                duration_years=prog.duration_years,
                faculty_id=fac.id,
                faculty_name=fac.name,
                institution_id=inst.id,
                institution_name=inst.name,
                institution_code=inst.code,
                institution_type=inst.institution_type,
                min_score=min_score,
            )
        )
    return results


@router.get("/{programme_id}", response_model=ProgrammeDetailOut)
def get_programme_detail(programme_id: int, db: Session = Depends(get_db)):
    prog_tuple = (
        db.query(Programme, Faculty, Institution)
        .join(Faculty, Programme.faculty_id == Faculty.id)
        .join(Institution, Faculty.institution_id == Institution.id)
        .filter(Programme.id == programme_id)
        .first()
    )
    if not prog_tuple:
        raise HTTPException(status_code=404, detail="Programme not found")

    prog, fac, inst = prog_tuple

    active_pv = (
        db.query(PolicyVersion)
        .filter(
            PolicyVersion.programme_id == prog.id,
            PolicyVersion.status == PolicyStatus.ACTIVE,
        )
        .first()
    )

    rules_out = []
    cycle = "2025/2026"
    min_score = 180

    if active_pv:
        cycle = active_pv.admission_cycle
        for r in active_pv.rules:
            conds_out = [
                RuleConditionOut(
                    criterion=c.criterion.value,
                    operator=c.operator.value,
                    target_value=c.target_value,
                )
                for c in r.conditions
            ]
            if r.rule_type.value == "UTME_SCORE" and r.conditions:
                min_score = r.conditions[0].target_value.get("min_score", 180)

            doc = r.document or (active_pv.document if active_pv else None)
            doc_title = doc.title if doc else None
            doc_type = doc.document_type if doc else None
            doc_auth = doc.issuing_authority if doc else None

            rules_out.append(
                AdmissionRuleOut(
                    id=r.id,
                    rule_code=r.rule_code,
                    rule_type=r.rule_type.value,
                    description=r.description,
                    is_mandatory=r.is_mandatory,
                    source_citation=r.source_citation,
                    source_page=r.source_page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                    conditions=conds_out,
                )
            )

    return ProgrammeDetailOut(
        id=prog.id,
        name=prog.name,
        degree_awarded=prog.degree_awarded,
        duration_years=prog.duration_years,
        faculty_id=fac.id,
        faculty_name=fac.name,
        institution_id=inst.id,
        institution_name=inst.name,
        institution_code=inst.code,
        institution_type=inst.institution_type,
        min_score=min_score,
        admission_cycle=cycle,
        rules=rules_out,
    )
