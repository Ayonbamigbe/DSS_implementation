from enum import Enum
from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field


class EvaluationVerdict(str, Enum):
    ELIGIBLE = "ELIGIBLE"
    INELIGIBLE = "INELIGIBLE"
    INDETERMINATE = "INDETERMINATE"


class RuleEvaluationStatus(str, Enum):
    SATISFIED = "SATISFIED"
    VIOLATED = "VIOLATED"
    INDETERMINATE = "INDETERMINATE"


# O-Level Grade mappings (Lower numeric rank = better performance)
# A1=1 .. C6=6 are Credits/Distinctions. D7=7, E8=8 are Passes. F9=9 is Fail.
GRADE_RANKS: Dict[str, int] = {
    "A1": 1,
    "B2": 2,
    "B3": 3,
    "C4": 4,
    "C5": 5,
    "C6": 6,
    "D7": 7,
    "E8": 8,
    "F9": 9,
}

CREDIT_THRESHOLD_RANK = 6  # Grade rank <= 6 means Credit or better


class OLevelResultInput(BaseModel):
    subject: str
    grade: str
    sitting_number: int = Field(default=1, ge=1, le=2)
    exam_board: Optional[str] = "WAEC"


class CandidateProfileInput(BaseModel):
    utme_score: Optional[int] = Field(None, ge=0, le=400)
    utme_subjects: Optional[List[str]] = None
    olevel_results: List[OLevelResultInput] = Field(default_factory=list)
    sittings_count: int = Field(default=1, ge=1, le=2)
    state_of_origin: Optional[str] = None
    preferred_institution_type: Optional[str] = None  # Federal, State, Private
    age: Optional[int] = Field(None, ge=0, le=120)
    date_of_birth: Optional[str] = None

    def get_effective_age(self, reference_date_str: str = "2025-09-30") -> Optional[int]:
        """Calculates candidate age as of the statutory admission cycle reference date."""
        if self.age is not None:
            return self.age
        if self.date_of_birth:
            try:
                from datetime import datetime
                dob = datetime.strptime(self.date_of_birth.strip(), "%Y-%m-%d").date()
                ref = datetime.strptime(reference_date_str, "%Y-%m-%d").date()
                return ref.year - dob.year - ((ref.month, ref.day) < (dob.month, dob.day))
            except Exception:
                return None
        return None


class RuleTrace(BaseModel):
    rule_id: Optional[int] = None
    policy_version_id: Optional[int] = None
    rule_code: str
    rule_type: str
    description: str
    status: RuleEvaluationStatus
    candidate_value: Any
    required_value: Any
    trace_message: str
    policy_citation: str
    source_page: Optional[int] = None
    document_title: Optional[str] = None
    document_type: Optional[str] = None
    issuing_authority: Optional[str] = None
    source_url: Optional[str] = None
    verification_status: Optional[str] = "PROVISIONAL"


class RecommendedProgramme(BaseModel):
    programme_id: int
    programme_name: str
    faculty_name: str
    institution_id: int
    institution_name: str
    institution_code: str
    institution_type: str
    min_score: int
    match_score: float  # 0.0 - 100.0
    rationale: str
    satisfied_conditions_summary: List[str]


class EvaluationResult(BaseModel):
    verdict: EvaluationVerdict
    programme_id: int
    programme_name: str
    institution_name: str
    admission_cycle: str
    policy_version_id: Optional[int] = None
    contributing_rule_ids: List[int] = Field(default_factory=list)
    summary_explanation: str
    traces: List[RuleTrace]
    satisfied_rules: List[RuleTrace]
    violated_rules: List[RuleTrace]
    indeterminate_rules: List[RuleTrace]
    recommended_alternatives: List[RecommendedProgramme] = Field(default_factory=list)
    execution_time_ms: float = 0.0
