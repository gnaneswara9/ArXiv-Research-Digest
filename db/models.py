from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import declarative_base, relationship
from db.base import Base

class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    paper_id = Column(String, unique=True, index=True)
    title = Column(String)
    authors = Column(String)
    summary = Column(Text)
    published = Column(DateTime)
    link = Column(String)
    ai_summary = Column(Text)
    keywords = Column(String)

