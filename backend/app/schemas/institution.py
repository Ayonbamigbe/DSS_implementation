from typing import Optional, List
from pydantic import BaseModel


class FacultyBase(BaseModel):
    id: int
    name: str
    code: str

    class Config:
        from_attributes = True


class InstitutionBase(BaseModel):
    id: int
    name: str
    code: str
    institution_type: str
    state: str
    geopolitical_zone: str
    website_url: Optional[str] = None

    class Config:
        from_attributes = True


class InstitutionDetail(InstitutionBase):
    faculties: List[FacultyBase] = []
