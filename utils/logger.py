# utils/logger.py
import logging
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Configure the global logger
logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler("arxiv_digest.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("arxiv_digest")
