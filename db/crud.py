# db/crud.py
from sqlalchemy.orm import Session
from db.models import Paper
from sqlalchemy.exc import IntegrityError
from datetime import datetime

def store_paper(db: Session, paper_data: dict, summary: str, keywords: list):
    """Store a paper in the database if not already present."""
    paper_id = paper_data["paper_id"]

    existing = db.query(Paper).filter(Paper.paper_id == paper_id).first()
    if existing:
        return existing

    new_paper = Paper(
        paper_id=paper_id,
        title=paper_data["title"],
        # Convert list of authors to a single string
        authors=", ".join(paper_data.get("authors", [])) if isinstance(paper_data.get("authors"), list) else str(paper_data.get("authors")),
        summary=paper_data["summary"],
        published=datetime.fromisoformat(paper_data["published"].split("T")[0]),
        link=paper_data["link"],
        ai_summary=summary,
        # Convert keywords list to string
        keywords=", ".join(keywords) if isinstance(keywords, list) else str(keywords)
    )

    db.add(new_paper)
    try:
        db.commit()
        db.refresh(new_paper)
        return new_paper
    except IntegrityError:
        db.rollback()
        return None



def get_papers_by_date(db: Session, start_date: str, end_date: str):
    """Fetch papers published between start_date and end_date."""
    return (
        db.query(Paper)
        .filter(Paper.published >= start_date, Paper.published <= end_date)
        .all()
    )


def get_papers_by_keyword(db: Session, keyword: str):
    """Fetch papers containing a given keyword."""
    return db.query(Paper).filter(Paper.keywords.like(f"%{keyword}%")).all()


def get_all_papers(db: Session, limit: int = 20):
    """Fetch the most recent N papers."""
    return db.query(Paper).order_by(Paper.published.desc()).limit(limit).all()


def delete_old_papers(db: Session, before_date: str):
    """Delete papers older than a given date (optional cleanup)."""
    old_papers = db.query(Paper).filter(Paper.published < before_date).all()
    count = len(old_papers)
    for paper in old_papers:
        db.delete(paper)
    db.commit()
    return count
