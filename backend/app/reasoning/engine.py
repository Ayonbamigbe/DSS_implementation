import time
from typing import List, Dict, Any, Optional
from backend.app.reasoning.types import (
    CandidateProfileInput,
    EvaluationVerdict,
    RuleEvaluationStatus,
    RuleTrace,
    EvaluationResult,
)
from backend.app.reasoning.predicates import (
    check_utme_score,
    check_utme_subjects,
    check_olevel_requirements,
    check_sittings,
)
from backend.app.reasoning.explainer import generate_explanation
from backend.app.reasoning.recommender import rank_recommendations


class ConstraintReasoningEngine:
    """Symbolic Constraint Reasoning Engine for Nigerian University Admission Eligibility.

    Implements tri-state evaluation E(c, p) in {ELIGIBLE, INELIGIBLE, INDETERMINATE}
    with auditable trace generation and alternative recommendation.
    """

    @staticmethod
    def evaluate_programme_rules(
        candidate: CandidateProfileInput,
        rules_data: List[Dict[str, Any]],
    ) -> List[RuleTrace]:
        """Evaluates a candidate profile against a list of rule definitions."""
        traces: List[RuleTrace] = []

        for rule in rules_data:
            rtype = rule.get("rule_type")
            code = rule.get("rule_code", "RULE")
            desc = rule.get("description", "")
            citation = rule.get("source_citation", "JAMB Admission Brochure")
            page = rule.get("source_page")
            doc_title = rule.get("document_title")
            doc_type = rule.get("document_type")
            doc_auth = rule.get("issuing_authority")
            cond = rule.get("condition", {})

            trace = None
            if rtype == "UTME_SCORE":
                trace = check_utme_score(
                    candidate_score=candidate.utme_score,
                    condition_data=cond,
                    rule_code=code,
                    description=desc,
                    citation=citation,
                    page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                )

            elif rtype == "UTME_SUBJECTS":
                trace = check_utme_subjects(
                    candidate_subjects=candidate.utme_subjects,
                    condition_data=cond,
                    rule_code=code,
                    description=desc,
                    citation=citation,
                    page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                )

            elif rtype == "OLEVEL_COMPULSORY":
                trace = check_olevel_requirements(
                    candidate_qualifications=candidate.olevel_results,
                    condition_data=cond,
                    rule_code=code,
                    description=desc,
                    citation=citation,
                    sittings_count=candidate.sittings_count,
                    page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                )

            elif rtype == "OLEVEL_SITTINGS":
                trace = check_sittings(
                    candidate_sittings=candidate.sittings_count,
                    condition_data=cond,
                    rule_code=code,
                    description=desc,
                    citation=citation,
                    page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                )

            if trace:
                trace.source_url = rule.get("source_url")
                trace.verification_status = rule.get("verification_status", "PROVISIONAL") or "PROVISIONAL"
                traces.append(trace)

        return traces

    @classmethod
    def evaluate(
        cls,
        candidate: CandidateProfileInput,
        programme_id: int,
        programme_name: str,
        faculty_name: str,
        institution_name: str,
        admission_cycle: str,
        rules_data: List[Dict[str, Any]],
        candidate_catalog: Optional[List[Dict[str, Any]]] = None,
        institution_id: Optional[int] = None,
    ) -> EvaluationResult:
        """Evaluates a candidate profile against target programme rules and computes alternatives."""
        start_time = time.perf_counter()

        traces = cls.evaluate_programme_rules(candidate, rules_data)

        satisfied = [t for t in traces if t.status == RuleEvaluationStatus.SATISFIED]
        violated = [t for t in traces if t.status == RuleEvaluationStatus.VIOLATED]
        indeterminate = [t for t in traces if t.status == RuleEvaluationStatus.INDETERMINATE]

        # Tri-State Logic:
        # 1. Any hard constraint violated -> INELIGIBLE
        # 2. Else any hard constraint indeterminate -> INDETERMINATE
        # 3. Else all satisfied -> ELIGIBLE
        if len(violated) > 0:
            verdict = EvaluationVerdict.INELIGIBLE
        elif len(indeterminate) > 0:
            verdict = EvaluationVerdict.INDETERMINATE
        else:
            verdict = EvaluationVerdict.ELIGIBLE

        explanation = generate_explanation(
            verdict=verdict,
            programme_name=programme_name,
            institution_name=institution_name,
            admission_cycle=admission_cycle,
            traces=traces,
        )

        recommended_alternatives = []
        if verdict == EvaluationVerdict.INELIGIBLE and candidate_catalog:
            # Search alternative programmes that the candidate is 100% eligible for
            eligible_alternatives = []
            for alt in candidate_catalog:
                if alt["id"] == programme_id:
                    continue
                alt_traces = cls.evaluate_programme_rules(candidate, alt.get("rules", []))
                alt_violated = [t for t in alt_traces if t.status == RuleEvaluationStatus.VIOLATED]
                alt_indeterminate = [t for t in alt_traces if t.status == RuleEvaluationStatus.INDETERMINATE]

                if len(alt_violated) == 0 and len(alt_indeterminate) == 0:
                    alt_data = dict(alt)
                    alt_data["satisfied_summary"] = [
                        t.trace_message for t in alt_traces if t.status == RuleEvaluationStatus.SATISFIED
                    ]
                    eligible_alternatives.append(alt_data)

            recommended_alternatives = rank_recommendations(
                candidate=candidate,
                target_programme_id=programme_id,
                target_faculty=faculty_name,
                eligible_programmes=eligible_alternatives,
                target_institution_id=institution_id,
                preferred_institution_type=candidate.preferred_institution_type,
            )

        execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)

        return EvaluationResult(
            verdict=verdict,
            programme_id=programme_id,
            programme_name=programme_name,
            institution_name=institution_name,
            admission_cycle=admission_cycle,
            summary_explanation=explanation,
            traces=traces,
            satisfied_rules=satisfied,
            violated_rules=violated,
            indeterminate_rules=indeterminate,
            recommended_alternatives=recommended_alternatives,
            execution_time_ms=execution_time_ms,
        )
