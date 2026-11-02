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


class VerdictStatus(str, enum.Enum):
    ELIGIBLE = "ELIGIBLE"
    INELIGIBLE = "INELIGIBLE"
    INDETERMINATE = "INDETERMINATE"


class ConstraintStatus(str, enum.Enum):
    SATISFIED = "SATISFIED"
    VIOLATED = "VIOLATED"
    INDETERMINATE = "INDETERMINATE"


class EligibilityAssessment(Base):
    __tablename__ = "eligibility_assessments"

    id = Column(Integer, primary_key=True, index=True)
    profile_id = Column(
        Integer,
        ForeignKey("candidate_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    programme_id = Column(Integer, ForeignKey("programmes.id", ondelete="CASCADE"), nullable=False)
    policy_version_id = Column(Integer, ForeignKey("policy_versions.id", ondelete="CASCADE"), nullable=False)
    verdict = Column(Enum(VerdictStatus, native_enum=False), nullable=False)
    summary_explanation = Column(Text, nullable=False)
    execution_time_ms = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    profile = relationship("CandidateProfile", back_populates="assessments")
    programme = relationship("Programme", back_populates="assessments")
    policy_version = relationship("PolicyVersion", back_populates="assessments")
    constraint_results = relationship(
        "ConstraintResult",
        back_populates="assessment",
        cascade="all, delete-orphan",
    )
    recommendations = relationship(
        "Recommendation",
        back_populates="assessment",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<EligibilityAssessment(id={self.id}, verdict='{self.verdict}')>"


class ConstraintResult(Base):
    __tablename__ = "constraint_results"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(
        Integer,
        ForeignKey("eligibility_assessments.id", ondelete="CASCADE"),
        nullable=False,
    )
    rule_id = Column(Integer, ForeignKey("admission_rules.id", ondelete="CASCADE"), nullable=False)
    status = Column(Enum(ConstraintStatus, native_enum=False), nullable=False)
    candidate_value = Column(JSON, nullable=True)
    required_value = Column(JSON, nullable=True)
    rule_trace_text = Column(Text, nullable=False)
    policy_citation = Column(String(255), nullable=False)

    assessment = relationship("EligibilityAssessment", back_populates="constraint_results")
    rule = relationship("AdmissionRule", back_populates="constraint_results")

    def __repr__(self):
        return f"<ConstraintResult(rule_id={self.rule_id}, status='{self.status}')>"


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(
        Integer,
        ForeignKey("eligibility_assessments.id", ondelete="CASCADE"),
        nullable=False,
    )
    alternative_programme_id = Column(Integer, ForeignKey("programmes.id", ondelete="CASCADE"), nullable=False)
    match_score = Column(Float, nullable=False)  # 0.0 to 100.0
    rationale = Column(Text, nullable=False)

    assessment = relationship("EligibilityAssessment", back_populates="recommendations")
    alternative_programme = relationship("Programme")

    def __repr__(self):
        return f"<Recommendation(programme_id={self.alternative_programme_id}, score={self.match_score})>"
