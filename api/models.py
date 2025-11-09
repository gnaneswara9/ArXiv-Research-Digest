# api/models.py
from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime


class PaperBase(BaseModel):
    paper_id: str
    title: str
    authors: List[str]
    summary: str
    published: datetime
    link: str

class PaperOut(PaperBase):
    ai_summary: Optional[str] = None
    keywords: Optional[List[str]] = None
    model_config = ConfigDict(from_attributes=True) # allows reading from SQLAlchemy objects

class DigestResponse(BaseModel):
    category: str
    start_date: str
    end_date: str
    total_papers: int
    papers: List[PaperOut]
