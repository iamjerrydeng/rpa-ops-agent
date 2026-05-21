"""SQLAlchemy engine and session management."""

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.config import get_settings


def build_engine(database_url: str | None = None):
    """Create a SQLAlchemy engine with production-ready pool settings."""
    url = database_url or get_settings().database_url
    return create_engine(
        url,
        pool_size=5,
        max_overflow=10,
        pool_pre_ping=True,       # Detect stale connections
        pool_recycle=1800,         # Recycle connections every 30 min
        echo=False,
    )


# Default engine and session factory
engine = build_engine()
SessionFactory = sessionmaker(bind=engine, expire_on_commit=False)


def get_session() -> Session:
    """Create and return a new database session. Caller must close it."""
    return SessionFactory()
