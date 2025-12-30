from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.core import settings

enginer = create_engine(url=settings.DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = Session(bind=enginer, autocommit=False, autoflush=False)