from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.db.session import Base


class Institution(Base):
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    code = Column(String(50), nullable=False, unique=True, index=True)
    institution_type = Column(String(50), nullable=False)  # Federal, State, Private
    state = Column(String(100), nullable=False)
    geopolitical_zone = Column(String(50), nullable=False)
    website_url = Column(String(255), nullable=True)

    faculties = relationship("Faculty", back_populates="institution", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Institution(code='{self.code}', name='{self.name}')>"


class Faculty(Base):
    __tablename__ = "faculties"

    id = Column(Integer, primary_key=True, index=True)
    institution_id = Column(Integer, ForeignKey("institutions.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    code = Column(String(50), nullable=False)

    institution = relationship("Institution", back_populates="faculties")
    programmes = relationship("Programme", back_populates="faculty", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Faculty(code='{self.code}', name='{self.name}')>"
