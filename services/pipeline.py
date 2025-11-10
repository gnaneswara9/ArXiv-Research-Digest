from services.arxiv_fetcher import fetch_arxiv_papers
from services.summarizer import summarize_paper
from services.keyword_extractor import extract_keywords
from db.base import SessionLocal
from db.crud import store_paper
from utils.logger import logger

logger.info("Fetching papers from arXiv...")
#logger.error("Summarization failed", exc_info=True)



def process_papers(category="cs.AI", max_count=20):
    db = SessionLocal()
    logger.info("called")
    try:
        logger.info("ff")
        papers = fetch_arxiv_papers(category, max_results=max_count)
        for p in papers:
            summary = summarize_paper(p["summary"])
            keywords = extract_keywords(summary)
            store_paper(db, p, summary, keywords)
    finally:
        db.close()

#process_papers()