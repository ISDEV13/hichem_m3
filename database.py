from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from orm_models import Base

DATABASE_URL = "sqlite:///ma_base.db"

# check_same_thread=False nécessaire pour SQLite avec FastAPI (multi-thread)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine)


def get_db():
    """Dépendance FastAPI : ouvre une session et la ferme après chaque requête."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
