# services/keyword_extractor.py
from keybert import KeyBERT
from utils.logger import logger

kw_model = KeyBERT()

def extract_keywords(summary: str):
    try:
        keywords = kw_model.extract_keywords(summary, keyphrase_ngram_range=(1, 2), stop_words='english')
        # Take only top 5 keywords
        return [kw for kw, score in keywords[:5]]
    except Exception as e:
        logger.error("Keyword extraction failed", exc_info=True)
        return []
