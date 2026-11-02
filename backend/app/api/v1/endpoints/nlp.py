from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from backend.app.db.session import get_db
from backend.app.models.pending_rule import PendingExtractedRule, PendingStatus
from backend.app.models.rule import AdmissionRule, RuleCondition, CriterionType, ComparisonOperator
from backend.app.models.policy import PolicyVersion, PolicyStatus
from backend.app.models.programme import Programme
from backend.app.nlp.parser import document_parser
from backend.app.schemas.pending_rule import (
    ExtractRulesRequest,
    ExtractRulesResponse,
    ExtractedCandidateOut,
    PendingRuleOut,
    ApproveRuleRequest,
    RejectRuleRequest,
    UpdatePendingRuleRequest,
)

router = APIRouter()


@router.post("/extract", response_model=ExtractRulesResponse)
def extract_rules_from_text(payload: ExtractRulesRequest, db: Session = Depends(get_db)):
    """
    Extract structured constraint rule candidates from unstructured or semi-structured brochure text.
    Optionally queues them in the Human-in-the-Loop pending repository for audit.
    """
    prog_code = "PROG"
    policy_ver_id = None
    if payload.programme_id:
        prog = db.query(Programme).filter(Programme.id == payload.programme_id).first()
        if prog:
            prog_code = prog.name.upper()[:8]
            active_ver = (
                db.query(PolicyVersion)
                .filter(PolicyVersion.programme_id == prog.id, PolicyVersion.status == PolicyStatus.ACTIVE)
                .first()
            )
            if active_ver:
                policy_ver_id = active_ver.id

    candidates = document_parser.parse_freeform_document(
        text=payload.raw_text,
        citation=payload.citation or "JAMB Brochure 2025/2026",
        page=payload.source_page,
        default_programme_code=prog_code,
    )

    out_candidates: List[ExtractedCandidateOut] = []
    for cand in candidates:
        pending_id = None
        if payload.auto_queue:
            pending_obj = PendingExtractedRule(
                programme_id=payload.programme_id,
                policy_version_id=policy_ver_id,
                raw_text_snippet=cand.raw_text,
                source_citation=cand.source_citation,
                source_page=cand.source_page,
                extracted_rule_type=cand.rule_type,
                extracted_rule_code=cand.rule_code,
                description=cand.description,
                extracted_conditions={
                    "criterion": cand.criterion.value,
                    "operator": cand.operator.value,
                    "target_value": cand.target_value,
                },
                confidence_score=cand.confidence_score,
                status=PendingStatus.PENDING_REVIEW,
            )
            db.add(pending_obj)
            db.commit()
            db.refresh(pending_obj)
            pending_id = pending_obj.id

        out_candidates.append(
            ExtractedCandidateOut(
                rule_type=cand.rule_type,
                rule_code=cand.rule_code,
                description=cand.description,
                criterion=cand.criterion,
                operator=cand.operator,
                target_value=cand.target_value,
                confidence_score=cand.confidence_score,
                source_citation=cand.source_citation,
                source_page=cand.source_page,
                raw_text=cand.raw_text,
                pending_rule_id=pending_id,
            )
        )

    return ExtractRulesResponse(count=len(out_candidates), candidates=out_candidates)


def _get_prog_and_inst_names(programme):
    if not programme:
        return None, None
    prog_name = programme.name
    inst_name = (
        programme.faculty.institution.name
        if (programme.faculty and programme.faculty.institution)
        else None
    )
    return prog_name, inst_name


@router.get("/pending", response_model=List[PendingRuleOut])
def list_pending_rules(
    status: Optional[PendingStatus] = Query(None, description="Filter by review status"),
    programme_id: Optional[int] = Query(None, description="Filter by programme ID"),
    db: Session = Depends(get_db),
):
    """List pending extracted rules in the verification queue."""
    query = db.query(PendingExtractedRule)
    if status:
        query = query.filter(PendingExtractedRule.status == status)
    if programme_id:
        query = query.filter(PendingExtractedRule.programme_id == programme_id)

    items = query.order_by(PendingExtractedRule.created_at.desc()).all()

    result: List[PendingRuleOut] = []
    for item in items:
        prog_name, inst_name = _get_prog_and_inst_names(item.programme)

        result.append(
            PendingRuleOut(
                id=item.id,
                programme_id=item.programme_id,
                programme_name=prog_name,
                institution_name=inst_name,
                raw_text_snippet=item.raw_text_snippet,
                source_citation=item.source_citation,
                source_page=item.source_page,
                extracted_rule_type=item.extracted_rule_type,
                extracted_rule_code=item.extracted_rule_code,
                description=item.description,
                extracted_conditions=item.extracted_conditions,
                confidence_score=item.confidence_score,
                status=item.status,
                reviewer_notes=item.reviewer_notes,
                approved_rule_id=item.approved_rule_id,
                created_at=item.created_at,
                reviewed_at=item.reviewed_at,
            )
        )
    return result


@router.post("/pending/{pending_id}/approve", response_model=PendingRuleOut)
def approve_pending_rule(
    pending_id: int, payload: ApproveRuleRequest, db: Session = Depends(get_db)
):
    """
    Human-in-the-Loop Approval: Commit an audited rule candidate to the active constraint engine repository.
    """
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail="Pending rule not found")

    if pending.status == PendingStatus.APPROVED:
        raise HTTPException(status_code=400, detail="Rule has already been approved")

    # Resolve PolicyVersion ID
    policy_version_id = pending.policy_version_id
    if not policy_version_id and pending.programme_id:
        p_ver = (
            db.query(PolicyVersion)
            .filter(
                PolicyVersion.programme_id == pending.programme_id,
                PolicyVersion.status == PolicyStatus.ACTIVE,
            )
            .first()
        )
        if p_ver:
            policy_version_id = p_ver.id

    if not policy_version_id:
        # Fallback to first active policy version in DB
        first_ver = db.query(PolicyVersion).first()
        if first_ver:
            policy_version_id = first_ver.id
        else:
            raise HTTPException(status_code=400, detail="No active policy version found to attach approved rule")

    cond_data = payload.modified_conditions or pending.extracted_conditions
    criterion_str = cond_data.get("criterion", "MIN_GRADE")
    operator_str = cond_data.get("operator", "LTE")
    target_val = cond_data.get("target_value", {})

    # Create active AdmissionRule
    new_rule = AdmissionRule(
        policy_version_id=policy_version_id,
        rule_type=pending.extracted_rule_type,
        rule_code=pending.extracted_rule_code,
        description=pending.description,
        is_mandatory=payload.is_mandatory,
        source_citation=pending.source_citation,
        source_page=pending.source_page,
    )
    db.add(new_rule)
    db.flush()

    # Create associated RuleCondition
    new_cond = RuleCondition(
        rule_id=new_rule.id,
        criterion=CriterionType(criterion_str),
        operator=ComparisonOperator(operator_str),
        target_value=target_val,
    )
    db.add(new_cond)

    # Update Pending Record
    pending.status = PendingStatus.APPROVED
    pending.approved_rule_id = new_rule.id
    pending.reviewer_notes = payload.notes
    pending.reviewed_at = datetime.utcnow()
    db.commit()
    db.refresh(pending)

    prog_name, inst_name = _get_prog_and_inst_names(pending.programme)

    return PendingRuleOut(
        id=pending.id,
        programme_id=pending.programme_id,
        programme_name=prog_name,
        institution_name=inst_name,
        raw_text_snippet=pending.raw_text_snippet,
        source_citation=pending.source_citation,
        source_page=pending.source_page,
        extracted_rule_type=pending.extracted_rule_type,
        extracted_rule_code=pending.extracted_rule_code,
        description=pending.description,
        extracted_conditions=pending.extracted_conditions,
        confidence_score=pending.confidence_score,
        status=pending.status,
        reviewer_notes=pending.reviewer_notes,
        approved_rule_id=pending.approved_rule_id,
        created_at=pending.created_at,
        reviewed_at=pending.reviewed_at,
    )


@router.post("/pending/{pending_id}/reject", response_model=PendingRuleOut)
def reject_pending_rule(pending_id: int, payload: RejectRuleRequest, db: Session = Depends(get_db)):
    """Reject an unverified or invalid extracted candidate rule."""
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail="Pending rule not found")

    pending.status = PendingStatus.REJECTED
    pending.reviewer_notes = payload.reason
    pending.reviewed_at = datetime.utcnow()
    db.commit()
    db.refresh(pending)

    prog_name, inst_name = _get_prog_and_inst_names(pending.programme)

    return PendingRuleOut(
        id=pending.id,
        programme_id=pending.programme_id,
        programme_name=prog_name,
        institution_name=inst_name,
        raw_text_snippet=pending.raw_text_snippet,
        source_citation=pending.source_citation,
        source_page=pending.source_page,
        extracted_rule_type=pending.extracted_rule_type,
        extracted_rule_code=pending.extracted_rule_code,
        description=pending.description,
        extracted_conditions=pending.extracted_conditions,
        confidence_score=pending.confidence_score,
        status=pending.status,
        reviewer_notes=pending.reviewer_notes,
        approved_rule_id=pending.approved_rule_id,
        created_at=pending.created_at,
        reviewed_at=pending.reviewed_at,
    )


@router.put("/pending/{pending_id}", response_model=PendingRuleOut)
def update_pending_rule(
    pending_id: int, payload: UpdatePendingRuleRequest, db: Session = Depends(get_db)
):
    """Modify extracted rule parameters prior to approval."""
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail="Pending rule not found")

    if payload.description:
        pending.description = payload.description
    if payload.extracted_conditions:
        pending.extracted_conditions = payload.extracted_conditions
    if payload.reviewer_notes:
        pending.reviewer_notes = payload.reviewer_notes

    pending.status = PendingStatus.MODIFIED
    db.commit()
    db.refresh(pending)

    prog_name, inst_name = _get_prog_and_inst_names(pending.programme)

    return PendingRuleOut(
        id=pending.id,
        programme_id=pending.programme_id,
        programme_name=prog_name,
        institution_name=inst_name,
        raw_text_snippet=pending.raw_text_snippet,
        source_citation=pending.source_citation,
        source_page=pending.source_page,
        extracted_rule_type=pending.extracted_rule_type,
        extracted_rule_code=pending.extracted_rule_code,
        description=pending.description,
        extracted_conditions=pending.extracted_conditions,
        confidence_score=pending.confidence_score,
        status=pending.status,
        reviewer_notes=pending.reviewer_notes,
        approved_rule_id=pending.approved_rule_id,
        created_at=pending.created_at,
        reviewed_at=pending.reviewed_at,
    )
