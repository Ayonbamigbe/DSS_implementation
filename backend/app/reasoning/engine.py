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
    check_institutional_exception,
    map_research_rule_to_production_schema,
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

        for rule_raw in rules_data:
            rule = map_research_rule_to_production_schema(rule_raw)
            rtype = rule.get("rule_type")
            code = rule.get("rule_code", "RULE")
            desc = rule.get("description", "")
            citation = rule.get("source_citation", "JAMB Admission Brochure")
            page = rule.get("source_page")
            doc_title = rule.get("document_title")
            doc_type = rule.get("document_type")
            doc_auth = rule.get("issuing_authority")
            cond = rule.get("condition", {})
            v_status = rule.get("verification_status", "PROVISIONAL") or "PROVISIONAL"
            r_id = rule.get("id") or rule.get("rule_id")
            pv_id = rule.get("policy_version_id")

            # UNSUPPORTED rules are non-authoritative and cannot enforce constraints
            if v_status == "UNSUPPORTED":
                traces.append(
                    RuleTrace(
                        rule_id=r_id,
                        policy_version_id=pv_id,
                        rule_code=code,
                        rule_type=rtype or "UNKNOWN",
                        description=desc,
                        status=RuleEvaluationStatus.INDETERMINATE,
                        candidate_value="N/A",
                        required_value="UNSUPPORTED",
                        trace_message=(
                            f"Rule '{code}' is marked UNSUPPORTED by official publications "
                            f"and cannot be authoritatively enforced."
                        ),
                        policy_citation=citation,
                        source_page=page,
                        document_title=doc_title,
                        document_type=doc_type,
                        issuing_authority=doc_auth,
                        source_url=rule.get("source_url"),
                        verification_status="UNSUPPORTED",
                    )
                )
                continue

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

            elif rtype in ("INSTITUTIONAL_EXCEPTION", "SPECIAL_WAIVER", "STATUTORY_AGE"):
                trace = check_institutional_exception(
                    candidate=candidate,
                    condition_data=cond,
                    rule_code=code,
                    description=desc,
                    citation=citation,
                    rule_type=rtype,
                    page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                )

            else:
                # Any unhandled or unsupported rule type MUST NOT be silently ignored!
                # Mark INDETERMINATE to prevent false ELIGIBLE verdicts.
                trace = RuleTrace(
                    rule_id=r_id,
                    policy_version_id=pv_id,
                    rule_code=code,
                    rule_type=rtype or "UNKNOWN",
                    description=desc,
                    status=RuleEvaluationStatus.INDETERMINATE,
                    candidate_value="UNSUPPORTED_RULE_TYPE",
                    required_value=str(cond),
                    trace_message=(
                        f"Rule '{code}' has unsupported type '{rtype}' and cannot be evaluated automatically; "
                        f"marked INDETERMINATE to prevent false ELIGIBLE verdict."
                    ),
                    policy_citation=citation,
                    source_page=page,
                    document_title=doc_title,
                    document_type=doc_type,
                    issuing_authority=doc_auth,
                    source_url=rule.get("source_url"),
                    verification_status=v_status,
                )

            if trace:
                if trace.rule_id is None:
                    trace.rule_id = r_id
                if trace.policy_version_id is None:
                    trace.policy_version_id = pv_id
                if trace.source_url is None:
                    trace.source_url = rule.get("source_url")
                trace.verification_status = v_status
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
        policy_version_id: Optional[int] = None,
    ) -> EvaluationResult:
        """
        Evaluates a candidate profile against target programme rules under authoritative evaluation policy:
         - VERIFIED, applicable rules may support definitive eligibility decisions.
         - UNSUPPORTED rules are never treated as authoritative.
         - PROVISIONAL rules must not silently determine definitive eligibility.
         - If mandatory policy coverage is incomplete/provisional, the system communicates uncertainty.
        """
        start_time = time.perf_counter()

        traces = cls.evaluate_programme_rules(candidate, rules_data)

        satisfied = [t for t in traces if t.status == RuleEvaluationStatus.SATISFIED]
        violated = [t for t in traces if t.status == RuleEvaluationStatus.VIOLATED]
        indeterminate = [t for t in traces if t.status == RuleEvaluationStatus.INDETERMINATE]

        # Authoritative Policy Partition
        verified_violated = [
            t for t in violated if getattr(t, "verification_status", "PROVISIONAL") == "VERIFIED"
        ]
        provisional_violated = [
            t for t in violated if getattr(t, "verification_status", "PROVISIONAL") == "PROVISIONAL"
        ]
        all_rules_verified = len(traces) > 0 and all(
            getattr(t, "verification_status", "PROVISIONAL") == "VERIFIED" for t in traces
        )

        # Tri-State Authoritative Decision Model:
        # 1. Any hard constraint verified as violated -> definitively INELIGIBLE
        # 2. Provisional rule violation without verified violation -> INDETERMINATE
        #    (unverified rule cannot authoritatively disqualify)
        # 3. Missing profile credential or indeterminate condition -> INDETERMINATE
        # 4. Profile satisfies all rules, but policy coverage contains PROVISIONAL rules
        #    -> INDETERMINATE (communicates uncertainty)
        # 5. Profile satisfies all mandatory constraints AND all rules are VERIFIED -> definitively ELIGIBLE
        if len(verified_violated) > 0:
            verdict = EvaluationVerdict.INELIGIBLE
        elif len(provisional_violated) > 0:
            verdict = EvaluationVerdict.INDETERMINATE
        elif len(indeterminate) > 0:
            verdict = EvaluationVerdict.INDETERMINATE
        elif not all_rules_verified:
            verdict = EvaluationVerdict.INDETERMINATE
        else:
            verdict = EvaluationVerdict.ELIGIBLE

        contributing_rule_ids = [
            t.rule_id for t in traces if t.rule_id is not None
        ] or [r["id"] for r in rules_data if "id" in r]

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
                alt_all_verified = len(alt_traces) > 0 and all(
                    getattr(t, "verification_status", "PROVISIONAL") == "VERIFIED"
                    for t in alt_traces
                )

                if len(alt_violated) == 0 and len(alt_indeterminate) == 0 and alt_all_verified:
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
            policy_version_id=policy_version_id,
            contributing_rule_ids=contributing_rule_ids,
            summary_explanation=explanation,
            traces=traces,
            satisfied_rules=satisfied,
            violated_rules=violated,
            indeterminate_rules=indeterminate,
            recommended_alternatives=recommended_alternatives,
            execution_time_ms=execution_time_ms,
        )
