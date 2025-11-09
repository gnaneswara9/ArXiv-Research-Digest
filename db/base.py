# db/base.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Default to local SQLite if no DB URL provided
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./arxiv_digest.db")

# For SQLite, need check_same_thread=False
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

# Create engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()

# Dependency for FastAPI endpoints 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
