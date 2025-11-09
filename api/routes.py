from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from db.base import get_db
from db import crud
from api.models import PaperOut, DigestResponse

router = APIRouter()

@router.get("/papers", response_model=List[PaperOut])
def get_recent_papers(limit: int = 20, db: Session = Depends(get_db)):
    """Return the most recent N papers."""
    papers = crud.get_all_papers(db, limit)
    return papers


@router.get("/papers/by_date", response_model=List[PaperOut])
def get_papers_by_date(start_date: str, end_date: str, db: Session = Depends(get_db)):
    """Return papers published between given dates."""
    papers = crud.get_papers_by_date(db, start_date, end_date)
    if not papers:
        raise HTTPException(status_code=404, detail="No papers found in this range.")
    return papers


@router.get("/papers/by_keyword", response_model=List[PaperOut])
def get_papers_by_keyword(keyword: str, db: Session = Depends(get_db)):
    """Return papers that include a given keyword."""
    papers = crud.get_papers_by_keyword(db, keyword)
    if not papers:
        raise HTTPException(status_code=404, detail=f"No papers found with keyword '{keyword}'.")
    return papers


@router.get("/digest", response_model=DigestResponse)
def get_digest(category: str, start_date: str, end_date: str, db: Session = Depends(get_db)):
    """Generate a research digest over a date range."""
    papers = crud.get_papers_by_date(db, start_date, end_date)
    return {
        "category": category,
        "start_date": start_date,
        "end_date": end_date,
        "total_papers": len(papers),
        "papers": papers,
    }
