import json
import re
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional, Any
from datetime import datetime

from backend.app.db.session import get_db
from backend.app.core.security import get_current_admin
from backend.app.models.pending_rule import PendingExtractedRule, PendingStatus
from backend.app.models.rule import (
    AdmissionRule,
    RuleCondition,
    CriterionType,
    ComparisonOperator,
    RuleType,
)
from backend.app.models.policy import PolicyVersion, PolicyStatus, PolicyDocument
from backend.app.models.programme import Programme
from backend.app.models.institution import Institution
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


def _is_national_document(doc: PolicyDocument) -> bool:
    """Checks whether a policy document is an authoritative national publication governing all institutions."""
    title = (doc.title or "").lower()
    auth = (doc.issuing_authority or "").lower()
    dtype = (doc.document_type or "").lower()

    national_markers = (
        "jamb",
        "joint admissions and matriculation",
        "ibass",
        "waec",
        "west african examinations",
        "neco",
        "national examinations",
        "federal ministry of education",
        "national universities commission",
        "nuc",
    )
    return any(m in title or m in auth or m in dtype for m in national_markers)


def _validate_document_institution_compatibility(
    db: Session, doc: PolicyDocument, inst: Optional[Institution]
) -> None:
    """Ensures an institutional document is not being attached to an unrelated or conflicting university."""
    if not inst or not doc:
        return

    # National statutory publications (e.g. JAMB Brochure, WAEC syllabus) apply across all institutions
    if _is_national_document(doc):
        return

    inst_name = (inst.name or "").lower().strip()
    inst_code = (inst.code or "").lower().strip()
    doc_title = (doc.title or "").lower().strip()
    doc_auth = (doc.issuing_authority or "").lower().strip()

    title_words = set(re.findall(r"\b[a-zA-Z0-9]+\b", doc_title))
    auth_words = set(re.findall(r"\b[a-zA-Z0-9]+\b", doc_auth))

    # Matches current institution: full name or whole abbreviation token
    if len(inst_name) > 6 and (inst_name in doc_title or inst_name in doc_auth):
        return
    if inst_code and (inst_code in title_words or inst_code in auth_words):
        return

    # Check if document explicitly belongs to a different university
    other_institutions = db.query(Institution).filter(Institution.id != inst.id).all()
    for other in other_institutions:
        other_name = (other.name or "").lower().strip()
        other_code = (other.code or "").lower().strip()
        name_match = len(other_name) > 6 and (other_name in doc_title or other_name in doc_auth)
        code_match = len(other_code) >= 2 and (other_code in title_words or other_code in auth_words)
        if name_match or code_match:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=(
                    f"Policy document institutional mismatch: Document '{doc.title}' belongs to "
                    f"'{other.name}', which cannot govern statutory admission rules for '{inst.name}'."
                ),
            )


def _corroborate_snippet_against_rule(
    snippet: str,
    rule_type: Any,
    conditions: Any,
) -> tuple[bool, str]:
    """
    Validates that a quoted primary source snippet substantively corroborates
    the extracted rule conditions, preventing misleading VERIFIED statuses based
    solely on string presence or character length.
    """
    clean_snippet = (snippet or "").strip()
    if len(clean_snippet) < 15 or clean_snippet.upper() in (
        "N/A", "NONE", "NULL", "UNVERIFIED", "PLACEHOLDER"
    ):
        return False, "Snippet is empty, too short, or placeholder text."

    snippet_lower = clean_snippet.lower()
    rt_str = rule_type.value if hasattr(rule_type, "value") else str(rule_type)
    target_val = (
        conditions.get("target_value")
        if (isinstance(conditions, dict) and "target_value" in conditions)
        else conditions
    )

    if rt_str == "UTME_SCORE":
        score_terms = ("score", "cutoff", "cut-off", "points", "mark", "minimum", "utme", "jamb", "aggregate")
        has_score_term = any(term in snippet_lower for term in score_terms)
        has_number = bool(re.search(r"\b\d{2,3}\b", clean_snippet))
        if not (has_score_term and has_number):
            return False, "Snippet lacks authentic UTME threshold or cut-off score content."

    elif rt_str == "UTME_SUBJECTS":
        utme_terms = ("utme", "jamb", "subject", "combination", "english", "plus", "and any", "paper")
        if not any(term in snippet_lower for term in utme_terms):
            return False, "Snippet lacks UTME subject combination terminology."
        if isinstance(target_val, dict):
            req_subs = (
                target_val.get("required_subjects")
                or target_val.get("compulsory")
                or target_val.get("subjects")
                or []
            )
            if req_subs:
                matched_subs = [s for s in req_subs if s.lower() in snippet_lower]
                if not matched_subs:
                    return False, f"Snippet does not mention any required subject from condition ({req_subs})."

    elif rt_str == "OLEVEL_COMPULSORY":
        olevel_terms = ("credit", "credits", "o'level", "o level", "ssce", "waec", "neco", "nabteb", "gce", "pass")
        if not any(term in snippet_lower for term in olevel_terms):
            return False, "Snippet lacks O-Level qualification or credit requirement terminology."
        if isinstance(target_val, dict):
            comp_subs = (
                target_val.get("compulsory_subjects")
                or target_val.get("subjects")
                or []
            )
            if comp_subs:
                matched_subs = [s for s in comp_subs if s.lower() in snippet_lower]
                if not matched_subs:
                    return False, f"Snippet does not mention any compulsory subject from condition ({comp_subs})."

    elif rt_str == "OLEVEL_SITTINGS":
        sitting_terms = ("sitting", "sittings", "single sitting", "one sitting", "two sittings", "diet", "diets")
        if not any(term in snippet_lower for term in sitting_terms):
            return False, "Snippet lacks examination sitting restriction terminology."

    elif rt_str == "INSTITUTIONAL_EXCEPTION":
        exception_terms = ("special", "waiver", "remark", "concession", "accept", "require", "only", "does not")
        if not any(term in snippet_lower for term in exception_terms):
            return False, "Snippet lacks institutional exception, waiver, or remark terminology."

    return True, "Snippet substantively corroborates extracted rule conditions."


def _evaluate_rule_verification_status(
    payload: ApproveRuleRequest,
    pending: PendingExtractedRule,
    doc: Optional[PolicyDocument],
    prog: Programme,
    inst: Optional[Institution],
    cycle: str,
) -> tuple[str, list[str], dict]:
    """
    Evaluates whether an approved rule candidate satisfies strict primary-source criteria
    for VERIFIED status under Phase 2C.2 authoritative guidelines.

    Distinguishes four distinct evidence tiers:
      1. Reviewer Attestation (human expert attestation; not automated verification)
      2. Source-Document Availability (identifiable official issuing publication)
      3. Verified Passage Location (exact page number or section locator)
      4. Independently Corroborated Policy Content (authentic raw snippet matching extracted rule)

    Rules lacking required primary evidence remain PROVISIONAL.
    """
    missing_criteria = []
    provenance_tiers = {}

    # Tier 1: Reviewer Human Expert Attestation
    attested = bool(getattr(payload, "evidence_confirmed", False))
    provenance_tiers["reviewer_attestation"] = {
        "status": "CONFIRMED" if attested else "UNATTESTED",
        "description": "Human reviewer attestation of document inspection (manual review, not automated verification)",
    }
    if not attested:
        missing_criteria.append("Auditor did not confirm primary source evidence inspection")

    # Tier 2: Source-Document Availability
    doc_available = bool(doc and doc.title and doc.issuing_authority)
    provenance_tiers["source_document_availability"] = {
        "status": "AVAILABLE" if doc_available else "UNAVAILABLE",
        "document_title": doc.title if doc else None,
        "issuing_authority": doc.issuing_authority if doc else None,
        "source_url": doc.source_url if doc else None,
    }
    if not doc_available:
        missing_criteria.append("Tier 2: Official issuing document identity or authority is missing or unverified")

    # Tier 3: Verified Passage Location
    citation = (payload.source_citation or pending.source_citation or "").strip()
    page = payload.source_page if payload.source_page is not None else pending.source_page
    has_page_marker = any(m in citation.lower() for m in ("p.", "page", "section", "table", "item"))
    location_ok = bool((page is not None or has_page_marker) and len(citation) >= 5)
    provenance_tiers["passage_location"] = {
        "status": "VERIFIED" if location_ok else "UNVERIFIED",
        "source_citation": citation,
        "source_page": page,
    }
    if not location_ok:
        missing_criteria.append("Tier 3: Exact passage location (page number, table, or section) unverified")

    # Tier 4: Independently Corroborated Policy Content
    effective_rt = payload.modified_rule_type or pending.extracted_rule_type
    effective_cond = payload.modified_conditions or pending.extracted_conditions
    snippet = (pending.raw_text_snippet or "").strip()
    is_corroborated, corroboration_msg = _corroborate_snippet_against_rule(
        snippet, effective_rt, effective_cond
    )
    provenance_tiers["corroborated_content"] = {
        "status": "CORROBORATED" if is_corroborated else "UNCORROBORATED",
        "detail": corroboration_msg,
        "snippet_length": len(snippet),
        "catalog_aligned": bool(prog and inst),
    }
    if not is_corroborated:
        missing_criteria.append(f"Tier 4: {corroboration_msg}")
    if not prog or not inst:
        missing_criteria.append("Tier 4: Programme or institution catalog alignment unverified")

    # Admission Cycle Check
    if not cycle or len(cycle.strip()) < 4:
        missing_criteria.append("Admission cycle is invalid or unspecified")

    if not missing_criteria:
        return "VERIFIED", [], provenance_tiers
    return "PROVISIONAL", missing_criteria, provenance_tiers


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
    pending_id: int,
    payload: ApproveRuleRequest,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    """
    Human-in-the-Loop Approval: Commit an audited rule candidate to the active constraint engine repository.
    Enforces atomic transaction, strict policy-version integrity, semantic validation, and duplicate prevention.
    """
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail=f"Pending rule candidate #{pending_id} not found.")

    if pending.status == PendingStatus.APPROVED:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Rule candidate #{pending_id} has already been approved "
                f"(Approved Rule ID: #{pending.approved_rule_id})."
            ),
        )

    # 1. Target Programme Association: must be explicitly established
    target_programme_id = payload.programme_id or pending.programme_id
    if not target_programme_id:
        raise HTTPException(
            status_code=400,
            detail=(
                "Cannot approve rule without an explicit target degree programme association. "
                "Please assign a valid institution programme before committing to the policy repository."
            ),
        )

    prog = db.query(Programme).filter(Programme.id == target_programme_id).first()
    if not prog:
        raise HTTPException(
            status_code=400,
            detail=f"Target degree programme #{target_programme_id} does not exist in the institutional catalog.",
        )

    # 2. Resolve & Validate Programme Institution
    inst = prog.faculty.institution if (prog.faculty and prog.faculty.institution) else None

    # 3. Resolve PolicyVersion & PolicyDocument Association without arbitrary fallbacks
    target_doc_id = payload.document_id
    p_ver = None

    if pending.policy_version_id:
        p_ver = (
            db.query(PolicyVersion)
            .filter(
                PolicyVersion.id == pending.policy_version_id,
                PolicyVersion.programme_id == prog.id,
                PolicyVersion.status == PolicyStatus.ACTIVE,
            )
            .first()
        )

    if not p_ver:
        p_ver = (
            db.query(PolicyVersion)
            .filter(
                PolicyVersion.programme_id == prog.id,
                PolicyVersion.status == PolicyStatus.ACTIVE,
            )
            .first()
        )

    active_doc = None
    admission_cycle = "2025/2026"

    if p_ver:
        # If active policy version exists, validate its document association
        doc_id_to_check = target_doc_id or p_ver.document_id
        active_doc = db.query(PolicyDocument).filter(PolicyDocument.id == doc_id_to_check).first()
        if not active_doc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=(
                    f"Active policy version #{p_ver.id} references invalid or non-existent "
                    f"policy document #{doc_id_to_check}."
                ),
            )

        # Validate institution compatibility
        _validate_document_institution_compatibility(db, active_doc, inst)

        if target_doc_id and p_ver.document_id != target_doc_id:
            p_ver.document_id = active_doc.id

        # Validate admission cycle consistency
        if payload.admission_cycle and payload.admission_cycle.strip() != p_ver.admission_cycle.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=(
                    f"Admission cycle mismatch: Specified cycle '{payload.admission_cycle}' "
                    f"contradicts active policy version cycle '{p_ver.admission_cycle}'."
                ),
            )
        admission_cycle = p_ver.admission_cycle

    else:
        # NO active policy version exists for this programme.
        # Reject automatic creation unless an explicit, verified document_id was designated
        if not target_doc_id:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=(
                    f"Cannot activate rule: Programme '{prog.name}' ({inst.name if inst else ''}) "
                    "has no active policy version, and no authoritative policy document was specified. "
                    "An explicit document_id and admission_cycle are required to anchor the policy version."
                ),
            )

        active_doc = db.query(PolicyDocument).filter(PolicyDocument.id == target_doc_id).first()
        if not active_doc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Designated policy document #{target_doc_id} does not exist in the policy repository.",
            )

        _validate_document_institution_compatibility(db, active_doc, inst)

        admission_cycle = payload.admission_cycle or (
            f"{active_doc.publication_year}/{active_doc.publication_year + 1}"
            if active_doc.publication_year else "2025/2026"
        )

        p_ver = PolicyVersion(
            programme_id=prog.id,
            document_id=active_doc.id,
            admission_cycle=admission_cycle,
            version_tag="v1.0-audited",
            status=PolicyStatus.ACTIVE,
            created_at=datetime.utcnow(),
        )
        db.add(p_ver)
        db.flush()

    # Integrity verification: PolicyVersion must belong to target programme
    if p_ver.programme_id != prog.id:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Policy version integrity violation: PolicyVersion #{p_ver.id} belongs to "
                f"programme #{p_ver.programme_id}, but rule is being attached to programme #{prog.id} ('{prog.name}')."
            ),
        )

    # 3. Parse & Validate Condition Data
    rule_type = payload.modified_rule_type or pending.extracted_rule_type
    cond_data = payload.modified_conditions or pending.extracted_conditions

    if not isinstance(cond_data, dict):
        raise HTTPException(
            status_code=422,
            detail=(
                "Condition parameters must be a structured JSON object containing "
                "criterion, operator, and target_value."
            ),
        )

    criterion_str = cond_data.get("criterion", "MIN_GRADE")
    operator_str = cond_data.get("operator", "LTE")
    target_val = cond_data.get("target_value", {})

    try:
        criterion_enum = CriterionType(criterion_str)
    except ValueError:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid criterion type '{criterion_str}'. Valid criteria: {[c.value for c in CriterionType]}",
        )

    try:
        operator_enum = ComparisonOperator(operator_str)
    except ValueError:
        raise HTTPException(
            status_code=422,
            detail=(
                f"Invalid comparison operator '{operator_str}'. "
                f"Valid operators: {[o.value for o in ComparisonOperator]}"
            ),
        )

    if not isinstance(target_val, dict) or not target_val:
        raise HTTPException(
            status_code=422,
            detail=f"target_value must be a non-empty object containing parameters for rule type '{rule_type.value}'.",
        )

    # Specific semantic checks per rule type
    if rule_type == RuleType.UTME_SCORE:
        raw_score = target_val.get("min_score")
        if raw_score is None:
            raw_score = target_val.get("score")
        if raw_score is None:
            raise HTTPException(
                status_code=422,
                detail="UTME_SCORE rule requires 'min_score' or 'score' in target_value (e.g. {'min_score': 200}).",
            )
        try:
            score_val = int(raw_score)
            if score_val < 100 or score_val > 400:
                raise ValueError()
        except ValueError:
            raise HTTPException(
                status_code=422,
                detail="UTME_SCORE 'min_score' must be an integer between 100 and 400.",
            )
        target_val["min_score"] = score_val

    elif rule_type == RuleType.OLEVEL_SITTINGS:
        raw_sit = target_val.get("max_sittings")
        if raw_sit is None:
            raw_sit = target_val.get("sittings")
        if raw_sit is None:
            raise HTTPException(
                status_code=422,
                detail="OLEVEL_SITTINGS rule requires 'max_sittings' in target_value (e.g. {'max_sittings': 2}).",
            )
        try:
            sit_val = int(raw_sit)
            if sit_val not in (1, 2):
                raise ValueError()
        except ValueError:
            raise HTTPException(
                status_code=422,
                detail="OLEVEL_SITTINGS 'max_sittings' must be 1 or 2.",
            )
        target_val["max_sittings"] = sit_val

    elif rule_type == RuleType.UTME_SUBJECTS:
        req_subs = (
            target_val.get("required_subjects")
            or target_val.get("subjects")
            or target_val.get("compulsory")
        )
        if not isinstance(req_subs, list) or len(req_subs) == 0:
            raise HTTPException(
                status_code=422,
                detail="UTME_SUBJECTS rule requires a non-empty list of 'required_subjects' in target_value.",
            )
        target_val["required_subjects"] = req_subs

    elif rule_type == RuleType.OLEVEL_COMPULSORY:
        comp_subs = (
            target_val.get("compulsory_subjects")
            or target_val.get("subjects")
            or target_val.get("compulsory")
        )
        if not isinstance(comp_subs, list) or len(comp_subs) == 0:
            raise HTTPException(
                status_code=422,
                detail="OLEVEL_COMPULSORY rule requires a non-empty list of 'compulsory_subjects' in target_value.",
            )
        target_val["compulsory_subjects"] = comp_subs

    # 4. Check for Duplicate Active Rule in this Policy Version
    existing_rule = (
        db.query(AdmissionRule)
        .filter(
            AdmissionRule.policy_version_id == p_ver.id,
            AdmissionRule.rule_code == pending.extracted_rule_code,
        )
        .first()
    )
    if existing_rule:
        raise HTTPException(
            status_code=409,
            detail=(
                f"Rule conflict: An admission rule with code '{pending.extracted_rule_code}' already exists in "
                f"PolicyVersion #{p_ver.id} for '{prog.name}'. Review active rules to prevent duplicate overwrites."
            ),
        )

    # 5. Evaluate Evidence-Based Verification Status across 4 Provenance Tiers (Phase 2C.2)
    v_status, missing_criteria, provenance_tiers = _evaluate_rule_verification_status(
        payload=payload,
        pending=pending,
        doc=active_doc,
        prog=prog,
        inst=inst,
        cycle=admission_cycle,
    )

    # 6. Atomic Transaction Commit
    try:
        citation_text = (
            payload.source_citation
            or pending.source_citation
            or (active_doc.title if active_doc else "Official Policy")
        )
        page_val = payload.source_page if payload.source_page is not None else pending.source_page

        new_rule = AdmissionRule(
            policy_version_id=p_ver.id,
            document_id=p_ver.document_id,
            rule_type=rule_type,
            rule_code=pending.extracted_rule_code,
            description=pending.description,
            is_mandatory=payload.is_mandatory,
            source_citation=citation_text,
            source_page=page_val,
            verification_status=v_status,
        )
        db.add(new_rule)
        db.flush()

        new_cond = RuleCondition(
            rule_id=new_rule.id,
            criterion=criterion_enum,
            operator=operator_enum,
            target_value=target_val,
        )
        db.add(new_cond)

        auditor_name = current_admin.get("sub", "admin")
        timestamp_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

        # Compile audit trail with 4-tier primary source verification evidence
        prov_summary = (
            f"Provenance: Attestation={provenance_tiers['reviewer_attestation']['status']}, "
            f"Document={provenance_tiers['source_document_availability']['status']}, "
            f"Location={provenance_tiers['passage_location']['status']}, "
            f"Corroboration={provenance_tiers['corroborated_content']['status']}"
        )
        audit_trail_items = [
            f"Audited as {v_status} by {auditor_name} at {timestamp_str}",
            f"Evidence Verified: {getattr(payload, 'evidence_confirmed', False)}",
            prov_summary,
        ]
        if missing_criteria:
            audit_trail_items.append(f"Pending Evidence: {', '.join(missing_criteria)}")

        # Track parameter overrides in correction history
        if payload.modified_conditions and payload.modified_conditions != pending.extracted_conditions:
            audit_trail_items.append(f"Condition Override: {json.dumps(payload.modified_conditions)}")
        if payload.modified_rule_type and payload.modified_rule_type != pending.extracted_rule_type:
            audit_trail_items.append(
                f"RuleType Override: {pending.extracted_rule_type.value} -> {rule_type.value}"
            )

        notes_record = f"{payload.notes} [{'; '.join(audit_trail_items)}]"

        pending.programme_id = prog.id
        pending.policy_version_id = p_ver.id
        pending.extracted_rule_type = rule_type
        pending.extracted_conditions = cond_data
        pending.status = PendingStatus.APPROVED
        pending.approved_rule_id = new_rule.id
        pending.reviewer_notes = notes_record
        pending.reviewed_at = datetime.utcnow()

        db.commit()
        db.refresh(pending)

        # Invalidate in-memory caches so subsequent evaluation and programme queries pick up approved rules
        try:
            from backend.app.api.v1.endpoints.evaluation import invalidate_catalog_cache
            from backend.app.api.v1.endpoints.programmes import invalidate_programmes_cache
            invalidate_catalog_cache()
            invalidate_programmes_cache()
        except Exception:
            pass
    except HTTPException:
        db.rollback()
        raise
    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Database transaction failure during rule approval commit: {str(exc)}",
        )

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
def reject_pending_rule(
    pending_id: int,
    payload: RejectRuleRequest,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    """Reject an unverified or invalid extracted candidate rule with recorded auditor rationale."""
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail="Pending rule not found")

    if pending.status == PendingStatus.APPROVED:
        raise HTTPException(
            status_code=400,
            detail=(
                "Cannot reject a rule candidate that has already been approved and committed to the reasoning engine."
            ),
        )

    auditor_name = current_admin.get("sub", "admin")
    timestamp_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    notes = f"{payload.reason} [Rejected by {auditor_name} at {timestamp_str}]"

    pending.status = PendingStatus.REJECTED
    pending.reviewer_notes = notes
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
    pending_id: int,
    payload: UpdatePendingRuleRequest,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    """Modify extracted rule parameters prior to approval."""
    pending = db.query(PendingExtractedRule).filter(PendingExtractedRule.id == pending_id).first()
    if not pending:
        raise HTTPException(status_code=404, detail="Pending rule not found")

    if pending.status == PendingStatus.APPROVED:
        raise HTTPException(
            status_code=400,
            detail="Cannot modify a rule candidate that has already been approved and committed.",
        )

    if payload.programme_id:
        prog = db.query(Programme).filter(Programme.id == payload.programme_id).first()
        if not prog:
            raise HTTPException(status_code=400, detail=f"Programme #{payload.programme_id} does not exist.")
        pending.programme_id = payload.programme_id

    if payload.extracted_rule_type:
        pending.extracted_rule_type = payload.extracted_rule_type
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
