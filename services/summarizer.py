from transformers import pipeline
from utils.logger import logger
import os

os.environ["TRANSFORMERS_NO_TF"] = "1"  # Disable TensorFlow backend warnings

# Load the summarization model (one-time)
try:
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    logger.info("[OK] Loaded local summarization model: facebook/bart-large-cnn")
except Exception as e:
    summarizer = None
    logger.error("Failed to load summarization model", exc_info=True)


def summarize_paper(abstract: str) -> str:
    """Summarize the paper abstract using a local model, with debug logging."""
    if summarizer is None:
        print("[DEBUG] Model not loaded.")
        return "Summary unavailable (model load failed)."

    if not abstract or len(abstract.strip()) == 0:
        print("[DEBUG] Empty abstract.")
        return "No abstract provided."

    try:
        print("[DEBUG] Starting summarization for text length:", len(abstract))
        if len(abstract.split()) > 800:
            abstract = " ".join(abstract.split()[:800])
            print("[DEBUG] Abstract truncated to 800 words.")

        summary_output = summarizer(
            abstract,
            max_length=120,
            min_length=40,
            do_sample=False
        )

        print("[DEBUG] Raw model output:", summary_output)
        summary = summary_output[0]["summary_text"]
        print("[DEBUG] Summary generated successfully.")
        return summary.strip()

    except Exception as e:
        import traceback
        print("\n[ERROR] Summarization failed with exception:")
        traceback.print_exc()
        print("\n[DEBUG] Input abstract (first 300 chars):", abstract[:300])
        return "Summary unavailable due to processing error."
