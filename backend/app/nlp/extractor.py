import re
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from backend.app.models.rule import RuleType, CriterionType, ComparisonOperator
from backend.app.nlp.normalizer import (
    extract_subjects_from_text,
    normalize_sittings,
    extract_score_threshold,
    extract_credit_count,
)


class ExtractedRuleCandidate(BaseModel):
    rule_type: RuleType
    rule_code: str
    description: str
    criterion: CriterionType
    operator: ComparisonOperator
    target_value: Dict[str, Any]
    confidence_score: float = Field(ge=0.0, le=1.0)
    source_citation: str
    source_page: Optional[int] = None
    raw_text: str


class PolicyExtractor:
    """
    Domain-Specific Neuro-Symbolic NLP Policy Extractor.
    Translates unstructured regulatory brochures and departmental prospectuses
    into formally verifiable constraint candidates for human-in-the-loop audit.
    """

    def __init__(self):
        pass

    def extract_from_text(
        self,
        raw_text: str,
        citation: str = "JAMB Brochure 2025/2026",
        page: Optional[int] = None,
        programme_code: str = "PROG",
    ) -> List[ExtractedRuleCandidate]:
        """
        Analyze a text segment and synthesize constraint candidates.
        """
        results: List[ExtractedRuleCandidate] = []
        cleaned_text = raw_text.strip()
        if not cleaned_text:
            return results

        # 1. Check for O-Level Sitting Constraint
        sitting_rule = self._extract_sitting_rule(cleaned_text, citation, page, programme_code)
        if sitting_rule:
            results.append(sitting_rule)

        # 2. Check for UTME Score Cut-Off Constraint
        score_rule = self._extract_score_rule(cleaned_text, citation, page, programme_code)
        if score_rule:
            results.append(score_rule)

        # 3. Check for UTME Subject Combination Constraint
        utme_sub_rule = self._extract_utme_subjects_rule(cleaned_text, citation, page, programme_code)
        if utme_sub_rule:
            results.append(utme_sub_rule)

        # 4. Check for O-Level Subject Requirements Constraint
        olevel_sub_rule = self._extract_olevel_subjects_rule(cleaned_text, citation, page, programme_code)
        if olevel_sub_rule:
            results.append(olevel_sub_rule)

        # 5. Check for Institutional Special Waiver / Exception
        exception_rule = self._extract_exception_rule(cleaned_text, citation, page, programme_code)
        if exception_rule:
            results.append(exception_rule)

        return results

    def _extract_sitting_rule(
        self, text: str, citation: str, page: Optional[int], prog_code: str
    ) -> Optional[ExtractedRuleCandidate]:
        sittings = normalize_sittings(text)
        if sittings is not None:
            confidence = 0.95
            desc = (
                f"Requires candidate qualifications in a single sitting (maximum {sittings} sitting)"
                if sittings == 1
                else f"Accepts candidate qualifications in not more than {sittings} sittings"
            )
            return ExtractedRuleCandidate(
                rule_type=RuleType.OLEVEL_SITTINGS,
                rule_code=f"EXT_{prog_code}_SITTINGS_{sittings}",
                description=desc,
                criterion=CriterionType.MAX_SITTINGS,
                operator=ComparisonOperator.LTE,
                target_value={"max_sittings": sittings},
                confidence_score=confidence,
                source_citation=citation,
                source_page=page,
                raw_text=text,
            )
        return None

    def _extract_score_rule(
        self, text: str, citation: str, page: Optional[int], prog_code: str
    ) -> Optional[ExtractedRuleCandidate]:
        # Check if text refers to UTME cutoff / score / mark
        if not re.search(r"\b(utme|jamb|score|cutoff|cut-off|points?|minimum score)\b", text, re.IGNORECASE):
            return None

        score = extract_score_threshold(text)
        if score and 140 <= score <= 400:
            confidence = 0.92
            return ExtractedRuleCandidate(
                rule_type=RuleType.UTME_SCORE,
                rule_code=f"EXT_{prog_code}_UTME_SCORE_{score}",
                description=f"Minimum UTME Aggregate Score of {score} required for admission consideration",
                criterion=CriterionType.MIN_SCORE,
                operator=ComparisonOperator.GTE,
                target_value={"score": score},
                confidence_score=confidence,
                source_citation=citation,
                source_page=page,
                raw_text=text,
            )
        return None

    def _extract_utme_subjects_rule(
        self, text: str, citation: str, page: Optional[int], prog_code: str
    ) -> Optional[ExtractedRuleCandidate]:
        text_lower = text.lower()
        utme_keywords = ["utme subject", "jamb subject", "any three of", "plus english"]
        has_utme_context = any(kw in text_lower for kw in utme_keywords)
        if not has_utme_context and ("utme" not in text_lower and "jamb" not in text_lower):
            return None

        subjects = extract_subjects_from_text(text)
        if not subjects:
            return None

        # Always ensure English Language is in UTME
        compulsory: List[str] = []
        if "English Language" in subjects:
            compulsory.append("English Language")
        else:
            compulsory.append("English Language")

        # Partition into compulsory vs electives based on keywords like "any one of", "any two of"
        electives: List[str] = []
        min_electives = 0

        elective_split = re.split(r"\b(?:any\s+(?:one|two|three)\s+of|and\s+any\s+(?:one|two)\s+from)\b", text_lower)
        if len(elective_split) > 1:
            comp_part = elective_split[0]
            elec_part = elective_split[1]

            comp_found = extract_subjects_from_text(comp_part)
            for s in comp_found:
                if s not in compulsory:
                    compulsory.append(s)

            elec_found = extract_subjects_from_text(elec_part)
            for s in elec_found:
                if s not in compulsory and s not in electives:
                    electives.append(s)

            if "any one" in text_lower:
                min_electives = 1
            elif "any two" in text_lower:
                min_electives = 2
            elif "any three" in text_lower:
                min_electives = 3
        else:
            for s in subjects:
                if s not in compulsory:
                    compulsory.append(s)

        # If compulsory count is at least 3
        if len(compulsory) >= 3 or (len(compulsory) >= 2 and len(electives) >= 1):
            confidence = 0.90 if len(compulsory) == 4 else 0.85
            desc = f"UTME Subject Combination: {', '.join(compulsory)}"
            if electives:
                desc += f" and any {min_electives} of {', '.join(electives)}"

            return ExtractedRuleCandidate(
                rule_type=RuleType.UTME_SUBJECTS,
                rule_code=f"EXT_{prog_code}_UTME_SUBS",
                description=desc,
                criterion=CriterionType.REQUIRED_SUBJECT_SET,
                operator=ComparisonOperator.SUBSET_OF,
                target_value={
                    "compulsory": compulsory,
                    "electives": electives,
                    "min_electives": min_electives,
                },
                confidence_score=confidence,
                source_citation=citation,
                source_page=page,
                raw_text=text,
            )
        return None

    def _extract_olevel_subjects_rule(
        self, text: str, citation: str, page: Optional[int], prog_code: str
    ) -> Optional[ExtractedRuleCandidate]:
        text_lower = text.lower()
        # O-Level context indicators
        has_olevel_kw = any(
            kw in text_lower
            for kw in ["o'level", "o level", "ssce", "waec", "neco", "credit passes", "credits", "gce"]
        )
        if not has_olevel_kw and "utme" in text_lower:
            return None

        subjects = extract_subjects_from_text(text)
        if len(subjects) >= 3:
            total_credits, min_grade = extract_credit_count(text)
            confidence = 0.88 if "credit" in text_lower else 0.75
            desc = (
                f"Requires {total_credits} O-Level credit passes ({min_grade} or higher) "
                f"including {', '.join(subjects)}"
            )

            return ExtractedRuleCandidate(
                rule_type=RuleType.OLEVEL_COMPULSORY,
                rule_code=f"EXT_{prog_code}_OLEVEL_CREDITS",
                description=desc,
                criterion=CriterionType.MIN_GRADE,
                operator=ComparisonOperator.LTE,
                target_value={
                    "subjects": subjects,
                    "min_grade": min_grade,
                    "min_total_credits": total_credits,
                },
                confidence_score=confidence,
                source_citation=citation,
                source_page=page,
                raw_text=text,
            )
        return None

    def _extract_exception_rule(
        self, text: str, citation: str, page: Optional[int], prog_code: str
    ) -> Optional[ExtractedRuleCandidate]:
        text_lower = text.lower()
        # Exception / Special waiver context
        is_exception = any(
            kw in text_lower
            for kw in [
                "special consideration",
                "waiver",
                "remarks",
                "does not accept",
                "requires",
                "accepts",
                "only at one sitting",
            ]
        )
        if not is_exception:
            return None

        # Look for institution mentions
        known_insts = {
            "ibadan": "UI",
            "ui": "UI",
            "lagos": "UNILAG",
            "unilag": "UNILAG",
            "oau": "OAU",
            "ife": "OAU",
            "abu": "ABU",
            "zaria": "ABU",
            "covenant": "CU",
        }
        matched_inst = "GENERAL"
        for name, code in known_insts.items():
            if re.search(r"\b" + re.escape(name) + r"\b", text_lower):
                matched_inst = code
                break

        subs = extract_subjects_from_text(text)
        confidence = 0.85
        return ExtractedRuleCandidate(
            rule_type=RuleType.INSTITUTIONAL_EXCEPTION,
            rule_code=f"EXT_{matched_inst}_{prog_code}_EXCEPTION",
            description=f"Institutional Special Remark ({matched_inst}): {text.strip()}",
            criterion=CriterionType.SPECIAL_OVERRIDE,
            operator=ComparisonOperator.CUSTOM,
            target_value={
                "institution_code": matched_inst,
                "text_clause": text.strip(),
                "extracted_subjects": subs,
            },
            confidence_score=confidence,
            source_citation=citation,
            source_page=page,
            raw_text=text,
        )


policy_extractor = PolicyExtractor()
