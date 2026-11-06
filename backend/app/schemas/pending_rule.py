from pydantic import BaseModel, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from backend.app.models.rule import RuleType, CriterionType, ComparisonOperator
from backend.app.models.pending_rule import PendingStatus


class ExtractRulesRequest(BaseModel):
    raw_text: str
    citation: Optional[str] = "JAMB Brochure 2025/2026"
    source_page: Optional[int] = None
    programme_id: Optional[int] = None
    auto_queue: bool = True  # If true, automatically saves to pending_extracted_rules table


class ExtractedCandidateOut(BaseModel):
    rule_type: RuleType
    rule_code: str
    description: str
    criterion: CriterionType
    operator: ComparisonOperator
    target_value: Dict[str, Any]
    confidence_score: float
    source_citation: str
    source_page: Optional[int] = None
    raw_text: str
    pending_rule_id: Optional[int] = None


class ExtractRulesResponse(BaseModel):
    count: int
    candidates: List[ExtractedCandidateOut]


class PendingRuleOut(BaseModel):
    id: int
    programme_id: Optional[int] = None
    programme_name: Optional[str] = None
    institution_name: Optional[str] = None
    raw_text_snippet: str
    source_citation: str
    source_page: Optional[int] = None
    extracted_rule_type: RuleType
    extracted_rule_code: str
    description: str
    extracted_conditions: Dict[str, Any]
    confidence_score: float
    status: PendingStatus
    reviewer_notes: Optional[str] = None
    approved_rule_id: Optional[int] = None
    created_at: datetime
    reviewed_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class ApproveRuleRequest(BaseModel):
    programme_id: Optional[int] = None
    notes: Optional[str] = "Approved by admissions officer"
    modified_rule_type: Optional[RuleType] = None
    modified_conditions: Optional[Dict[str, Any]] = None
    is_mandatory: bool = True
    evidence_confirmed: bool = False
    document_id: Optional[int] = None
    admission_cycle: Optional[str] = None
    source_citation: Optional[str] = None
    source_page: Optional[int] = None

    model_config = ConfigDict(extra="ignore")


class RejectRuleRequest(BaseModel):
    reason: str = "Rejected: does not reflect current institutional policy"

    model_config = ConfigDict(extra="ignore")


class UpdatePendingRuleRequest(BaseModel):
    programme_id: Optional[int] = None
    extracted_rule_type: Optional[RuleType] = None
    description: Optional[str] = None
    extracted_conditions: Optional[Dict[str, Any]] = None
    reviewer_notes: Optional[str] = None

    model_config = ConfigDict(extra="ignore")
