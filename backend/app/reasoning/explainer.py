from typing import List
from backend.app.reasoning.types import (
    EvaluationVerdict,
    RuleEvaluationStatus,
    RuleTrace,
)


def generate_explanation(
    verdict: EvaluationVerdict,
    programme_name: str,
    institution_name: str,
    admission_cycle: str,
    traces: List[RuleTrace],
) -> str:
    """Generate a completely transparent, policy-grounded explanation from the evaluation traces.

    Zero hallucination guarantee: text is constructed strictly from evaluated predicates
    and official policy citations.
    """
    satisfied = [t for t in traces if t.status == RuleEvaluationStatus.SATISFIED]
    violated = [t for t in traces if t.status == RuleEvaluationStatus.VIOLATED]
    indeterminate = [t for t in traces if t.status == RuleEvaluationStatus.INDETERMINATE]

    if verdict == EvaluationVerdict.ELIGIBLE:
        summary_lines = [
            f"Candidate is **ELIGIBLE** for {programme_name} at {institution_name} "
            f"for the {admission_cycle} admission cycle.",
            "",
            "All mandatory admission constraints are satisfied:",
        ]
        for trace in satisfied:
            page_info = f", Page {trace.source_page}" if trace.source_page else ""
            summary_lines.append(
                f"- **{trace.rule_type}**: {trace.trace_message} " f"*(Policy: {trace.policy_citation}{page_info})*"
            )
        return "\n".join(summary_lines)

    elif verdict == EvaluationVerdict.INELIGIBLE:
        summary_lines = [
            f"Candidate is **INELIGIBLE** for {programme_name} at {institution_name} "
            f"for the {admission_cycle} admission cycle.",
            "",
            "The following mandatory requirement(s) were not satisfied:",
        ]
        for trace in violated:
            page_info = f", Page {trace.source_page}" if trace.source_page else ""
            summary_lines.append(
                f"- **{trace.rule_type} Failure**: {trace.trace_message} "
                f"*(Source: {trace.policy_citation}{page_info})*"
            )

        if satisfied:
            summary_lines.append("")
            summary_lines.append("Satisfied requirements:")
            for trace in satisfied:
                summary_lines.append(f"- {trace.rule_type}: {trace.trace_message}")

        return "\n".join(summary_lines)

    else:  # INDETERMINATE
        summary_lines = [
            f"Eligibility for {programme_name} at {institution_name} ({admission_cycle}) "
            "is currently **INDETERMINATE** because essential information is missing from the profile:",
            "",
        ]
        for trace in indeterminate:
            summary_lines.append(f"- **Missing {trace.rule_type}**: {trace.trace_message}")

        summary_lines.append("")
        summary_lines.append(
            "Please provide the missing academic credentials to complete formal eligibility evaluation."
        )
        return "\n".join(summary_lines)
