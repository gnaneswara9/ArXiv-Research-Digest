# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router
from db.base import Base, engine
from db.models import Paper
from scheduler.jobs import start_scheduler  # Optional, if you’ll automate pipeline
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize DB tables (creates if not exists)
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="ArXiv Research Digest API",
    description="Fetches, summarizes, and serves research papers from arXiv.",
    version="1.0.0"
)

# CORS Middleware (for when you build a frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend domain later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api")

# Optional: Start scheduler on app startup
@app.on_event("startup")
def startup_event():
    try:
        start_scheduler()  # if scheduler/jobs.py exists
    except Exception as e:
        print("Scheduler startup skipped or failed:", e)

# Health check route
@app.get("/")
def root():
    return {"message": "✅ ArXiv Research Digest API is running!"}
