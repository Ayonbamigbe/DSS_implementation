from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from backend.app.db.session import Base


class PolicyStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    SUPERSEDED = "SUPERSEDED"
    REJECTED = "REJECTED"


class DocumentCategory(str, enum.Enum):
    JAMB_BROCHURE = "JAMB Brochure & Guidelines"
    UNIVERSITY_PROSPECTUS = "University Prospectus"
    INSTITUTIONAL_SCREENING_NOTICE = "Institutional Screening Notice"
    DEPARTMENTAL_REQUIREMENTS = "Departmental Admission Requirements"
    OLEVEL_EXAM_GUIDANCE = "Official O-Level Examination Guidance"


class PolicyDocument(Base):
    __tablename__ = "policy_documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    issuing_authority = Column(String(100), nullable=False)  # JAMB, Senate, etc.
    document_type = Column(String(100), nullable=False)  # Brochure, Screening Notice, Prospectus, etc.
    publication_year = Column(Integer, nullable=False)
    source_url = Column(String(500), nullable=True)
    file_path = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    policy_versions = relationship("PolicyVersion", back_populates="document", cascade="all, delete-orphan")
    rules = relationship("AdmissionRule", back_populates="document")

    def __repr__(self):
        return f"<PolicyDocument(title='{self.title}', authority='{self.issuing_authority}')>"


class PolicyVersion(Base):
    __tablename__ = "policy_versions"

    id = Column(Integer, primary_key=True, index=True)
    programme_id = Column(Integer, ForeignKey("programmes.id", ondelete="CASCADE"), nullable=False)
    document_id = Column(Integer, ForeignKey("policy_documents.id", ondelete="CASCADE"), nullable=False)
    admission_cycle = Column(String(50), nullable=False)  # e.g., "2025/2026"
    version_tag = Column(String(50), nullable=False, default="v1.0")
    status = Column(
        Enum(PolicyStatus, native_enum=False),
        nullable=False,
        default=PolicyStatus.ACTIVE,
    )
    effective_from = Column(DateTime, nullable=True)
    effective_to = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    programme = relationship("Programme", back_populates="policy_versions")
    document = relationship("PolicyDocument", back_populates="policy_versions")
    rules = relationship("AdmissionRule", back_populates="policy_version", cascade="all, delete-orphan")
    assessments = relationship("EligibilityAssessment", back_populates="policy_version")

    def __repr__(self):
        return f"<PolicyVersion(cycle='{self.admission_cycle}', status='{self.status}')>"
