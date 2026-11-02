from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class PolicyDocumentOut(BaseModel):
    id: int
    title: str
    issuing_authority: str
    document_type: str
    publication_year: int
    source_url: Optional[str] = None
    created_at: Optional[datetime] = None
    rule_count: Optional[int] = 0

    model_config = ConfigDict(from_attributes=True)
