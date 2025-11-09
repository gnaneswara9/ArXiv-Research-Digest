# db/init_db.py
from db.base import Base, engine
from db.models import Paper

def init_db():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully in:", engine.url)

if __name__ == "__main__":
    init_db()
