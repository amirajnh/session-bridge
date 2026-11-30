"""Database connection.

By default the app uses a local SQLite file, so you can start without
installing anything. To use PostgreSQL, set DATABASE_URL, e.g.:

    DATABASE_URL=postgresql+psycopg://sessionbridge:sessionbridge@localhost:5432/sessionbridge
"""

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./sessionbridge.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """FastAPI dependency: one database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
