from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey,
    Enum,
    JSON,
    Text,
)
from sqlalchemy.orm import relationship
import enum
from backend.app.db.session import Base


class RuleType(str, enum.Enum):
    UTME_SCORE = "UTME_SCORE"
    UTME_SUBJECTS = "UTME_SUBJECTS"
    OLEVEL_COMPULSORY = "OLEVEL_COMPULSORY"
    OLEVEL_SITTINGS = "OLEVEL_SITTINGS"
    INSTITUTIONAL_EXCEPTION = "INSTITUTIONAL_EXCEPTION"


class CriterionType(str, enum.Enum):
    MIN_SCORE = "MIN_SCORE"
    REQUIRED_SUBJECT_SET = "REQUIRED_SUBJECT_SET"
    MIN_GRADE = "MIN_GRADE"
    MAX_SITTINGS = "MAX_SITTINGS"
    SPECIAL_OVERRIDE = "SPECIAL_OVERRIDE"


class ComparisonOperator(str, enum.Enum):
    GTE = "GTE"  # Greater than or equal (e.g. score >= 200)
    LTE = "LTE"  # Less than or equal (e.g. grade <= C6, sittings <= 2)
    SUBSET_OF = "SUBSET_OF"  # Required subjects must be subset of candidate subjects
    CONTAINS = "CONTAINS"
    IN_SET = "IN_SET"
    CUSTOM = "CUSTOM"


class AdmissionRule(Base):
    __tablename__ = "admission_rules"

    id = Column(Integer, primary_key=True, index=True)
    policy_version_id = Column(Integer, ForeignKey("policy_versions.id", ondelete="CASCADE"), nullable=False)
    document_id = Column(Integer, ForeignKey("policy_documents.id", ondelete="SET NULL"), nullable=True)
    rule_type = Column(Enum(RuleType, native_enum=False), nullable=False)
    rule_code = Column(String(100), nullable=False)  # e.g. "UTME_CS_SCORE"
    description = Column(String(500), nullable=False)
    is_mandatory = Column(Boolean, default=True)  # True = Hard constraint, False = Soft preference
    source_citation = Column(String(255), nullable=False)  # e.g., "JAMB Brochure 2025/2026, p. 142"
    source_page = Column(Integer, nullable=True)
    verification_status = Column(String(50), nullable=False, default="PROVISIONAL")

    policy_version = relationship("PolicyVersion", back_populates="rules")
    document = relationship("PolicyDocument", back_populates="rules")
    conditions = relationship("RuleCondition", back_populates="rule", cascade="all, delete-orphan")
    exceptions = relationship("RuleException", back_populates="rule", cascade="all, delete-orphan")
    constraint_results = relationship("ConstraintResult", back_populates="rule")

    def __repr__(self):
        return f"<AdmissionRule(code='{self.rule_code}', type='{self.rule_type}')>"


class RuleCondition(Base):
    __tablename__ = "rule_conditions"

    id = Column(Integer, primary_key=True, index=True)
    rule_id = Column(Integer, ForeignKey("admission_rules.id", ondelete="CASCADE"), nullable=False)
    criterion = Column(Enum(CriterionType, native_enum=False), nullable=False)
    operator = Column(Enum(ComparisonOperator, native_enum=False), nullable=False)
    target_value = Column(JSON, nullable=False)
    # target_value examples:
    # {"score": 200}
    # {"compulsory": ["Eng", "Math", "Phys"], "electives": ["Chem", "Bio"], "min_electives": 1}
    # {"subjects": ["Eng", "Math", "Phys", "Chem"], "min_grade": "C6", "min_total_credits": 5}
    # {"max_sittings": 1}

    rule = relationship("AdmissionRule", back_populates="conditions")

    def __repr__(self):
        return f"<RuleCondition(criterion='{self.criterion}', operator='{self.operator}')>"


class RuleException(Base):
    __tablename__ = "rule_exceptions"

    id = Column(Integer, primary_key=True, index=True)
    rule_id = Column(Integer, ForeignKey("admission_rules.id", ondelete="CASCADE"), nullable=False)
    institution_override_code = Column(String(50), nullable=True)
    exception_type = Column(String(50), nullable=False)  # "WAIVER", "EXCLUSION", "STRICTER"
    description = Column(Text, nullable=False)
    override_condition = Column(JSON, nullable=False)

    rule = relationship("AdmissionRule", back_populates="exceptions")

    def __repr__(self):
        return f"<RuleException(type='{self.exception_type}')>"
