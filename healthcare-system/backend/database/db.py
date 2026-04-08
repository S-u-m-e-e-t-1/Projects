from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database.base import Base
from sqlalchemy.orm import Session

DATABASE_URL = "sqlite:///./healthcare.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


        
def init_db():
    import backend.models  # ✅ loads all models
    Base.metadata.create_all(bind=engine)