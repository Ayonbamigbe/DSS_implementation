from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
    Enum,
    JSON,
    Text,
)
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from backend.app.db.session import Base
from backend.app.models.rule import RuleType


class PendingStatus(str, enum.Enum):
    PENDING_REVIEW = "PENDING_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    MODIFIED = "MODIFIED"


class PendingExtractedRule(Base):
    __tablename__ = "pending_extracted_rules"

    id = Column(Integer, primary_key=True, index=True)
    programme_id = Column(Integer, ForeignKey("programmes.id", ondelete="CASCADE"), nullable=True)
    policy_version_id = Column(Integer, ForeignKey("policy_versions.id", ondelete="CASCADE"), nullable=True)

    raw_text_snippet = Column(Text, nullable=False)
    source_citation = Column(String(255), nullable=False)
    source_page = Column(Integer, nullable=True)

    extracted_rule_type = Column(Enum(RuleType, native_enum=False), nullable=False)
    extracted_rule_code = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)
    extracted_conditions = Column(JSON, nullable=False)
    confidence_score = Column(Float, nullable=False, default=1.0)

    status = Column(
        Enum(PendingStatus, native_enum=False),
        nullable=False,
        default=PendingStatus.PENDING_REVIEW,
    )
    reviewer_notes = Column(Text, nullable=True)
    approved_rule_id = Column(Integer, ForeignKey("admission_rules.id", ondelete="SET NULL"), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)

    programme = relationship("Programme")
    policy_version = relationship("PolicyVersion")
    approved_rule = relationship("AdmissionRule")

    def __repr__(self):
        return (
            f"<PendingExtractedRule(code='{self.extracted_rule_code}', "
            f"type='{self.extracted_rule_type}', status='{self.status}')>"
        )
