from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.db.session import Base


class Programme(Base):
    __tablename__ = "programmes"

    id = Column(Integer, primary_key=True, index=True)
    faculty_id = Column(Integer, ForeignKey("faculties.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False, index=True)
    degree_awarded = Column(String(50), nullable=False, default="B.Sc")
    duration_years = Column(Integer, nullable=False, default=4)

    faculty = relationship("Faculty", back_populates="programmes")
    policy_versions = relationship("PolicyVersion", back_populates="programme", cascade="all, delete-orphan")
    assessments = relationship("EligibilityAssessment", back_populates="programme")

    def __repr__(self):
        return f"<Programme(name='{self.name}', degree='{self.degree_awarded}')>"
