from pydantic import BaseModel, ConfigDict, field_validator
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

    # Enable ORM object parsing
    model_config = ConfigDict(from_attributes=True)

    # ✅ Always convert strings → lists before serialization
    @field_validator("authors", "keywords", mode="before")
    @classmethod
    def split_string_fields(cls, v):
        if isinstance(v, str):
            # Convert "a, b, c" → ["a", "b", "c"]
            return [x.strip() for x in v.split(",") if x.strip()]
        return v


class DigestResponse(BaseModel):
    category: str
    start_date: str
    end_date: str
    total_papers: int
    papers: List[PaperOut]
