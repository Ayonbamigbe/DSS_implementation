from typing import Optional, List, Any
from pydantic import BaseModel, ConfigDict


class ProgrammeBase(BaseModel):
    id: int
    name: str
    degree_awarded: str
    duration_years: int
    faculty_id: int
    faculty_name: Optional[str] = None
    institution_id: Optional[int] = None
    institution_name: Optional[str] = None
    institution_code: Optional[str] = None
    institution_type: Optional[str] = None
    min_score: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class RuleConditionOut(BaseModel):
    criterion: str
    operator: str
    target_value: Any


class AdmissionRuleOut(BaseModel):
    id: int
    rule_code: str
    rule_type: str
    description: str
    is_mandatory: bool
    source_citation: str
    source_page: Optional[int] = None
    document_title: Optional[str] = None
    document_type: Optional[str] = None
    issuing_authority: Optional[str] = None
    source_url: Optional[str] = None
    verification_status: Optional[str] = "PROVISIONAL"
    conditions: List[RuleConditionOut] = []

    model_config = ConfigDict(from_attributes=True)


class ProgrammeDetailOut(ProgrammeBase):
    admission_cycle: Optional[str] = None
    rules: List[AdmissionRuleOut] = []
