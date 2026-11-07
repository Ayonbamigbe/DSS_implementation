from typing import Optional, List
from pydantic import BaseModel, Field
from backend.app.reasoning.types import (
    OLevelResultInput,
    EvaluationVerdict,
    RuleTrace,
    RecommendedProgramme,
)


class EvaluateCandidateRequest(BaseModel):
    programme_id: int
    utme_score: Optional[int] = Field(None, ge=0, le=400)
    utme_subjects: Optional[List[str]] = None
    olevel_results: List[OLevelResultInput] = Field(default_factory=list)
    sittings_count: int = Field(default=1, ge=1, le=2)
    state_of_origin: Optional[str] = None
    preferred_institution_type: Optional[str] = None
    session_id: Optional[str] = None
    age: Optional[int] = Field(None, ge=0, le=120)
    date_of_birth: Optional[str] = None


class EvaluateCandidateResponse(BaseModel):
    assessment_id: Optional[int] = None
    verdict: EvaluationVerdict
    programme_id: int
    programme_name: str
    faculty_name: str
    institution_name: str
    institution_code: str
    admission_cycle: str
    policy_version_id: Optional[int] = None
    contributing_rule_ids: List[int] = Field(default_factory=list)
    summary_explanation: str
    traces: List[RuleTrace]
    satisfied_rules: List[RuleTrace]
    violated_rules: List[RuleTrace]
    indeterminate_rules: List[RuleTrace]
    recommended_alternatives: List[RecommendedProgramme] = []
    execution_time_ms: float
