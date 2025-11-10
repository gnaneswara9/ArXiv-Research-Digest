from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router
from db.base import Base, engine
from db.models import Paper
from scheduler.jobs import start_scheduler
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ArXiv Research Digest API",
    description="Fetches, summarizes, and serves research papers from arXiv.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.on_event("startup")
def startup_event():
    if os.getenv("ENABLE_SCHEDULER", "false").lower() == "true":
        try:
            start_scheduler()
        except Exception as e:
            print("Scheduler startup skipped or failed:", e)
    else:
        print("⏸️ Scheduler disabled for this run — using existing database only.")

@app.get("/")
def root():
    return {"message": "✅ ArXiv Research Digest API is running!"}
