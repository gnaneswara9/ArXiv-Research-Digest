
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./arxiv_digest.db")
DEFAULT_CATEGORY = os.getenv("DEFAULT_CATEGORY", "cs.AI")
DEFAULT_FETCH_COUNT = int(os.getenv("DEFAULT_FETCH_COUNT", 50))
FETCH_INTERVAL_DAYS = int(os.getenv("FETCH_INTERVAL_DAYS", 1))
