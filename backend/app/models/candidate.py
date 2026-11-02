from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.db.session import Base


class CandidateProfile(Base):
    __tablename__ = "candidate_profiles"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(100), nullable=True, index=True)
    utme_score = Column(Integer, nullable=True)  # [0..400]
    utme_subjects = Column(JSON, nullable=True)  # List of 4 subjects e.g. ["English", "Maths", ...]
    sittings_count = Column(Integer, nullable=False, default=1)  # 1 or 2
    exam_type = Column(String(50), nullable=True, default="WAEC")  # WAEC, NECO, NABTEB, COMBINED
    state_of_origin = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    qualifications = relationship(
        "CandidateQualification",
        back_populates="profile",
        cascade="all, delete-orphan",
    )
    assessments = relationship(
        "EligibilityAssessment",
        back_populates="profile",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<CandidateProfile(id={self.id}, score={self.utme_score}, sittings={self.sittings_count})>"


class CandidateQualification(Base):
    __tablename__ = "candidate_qualifications"

    id = Column(Integer, primary_key=True, index=True)
    profile_id = Column(
        Integer,
        ForeignKey("candidate_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    subject = Column(String(100), nullable=False)
    grade = Column(String(5), nullable=False)  # A1, B2, B3, C4, C5, C6, D7, E8, F9
    sitting_number = Column(Integer, nullable=False, default=1)  # 1 or 2
    exam_board = Column(String(50), nullable=True, default="WAEC")

    profile = relationship("CandidateProfile", back_populates="qualifications")

    def __repr__(self):
        return f"<CandidateQualification(subject='{self.subject}', grade='{self.grade}')>"
