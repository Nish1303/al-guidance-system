"""Database engine / session management (SQLAlchemy 2.0 style).

SQLite is used for local development. Swapping DATABASE_URL in .env to a
postgresql+psycopg:// URL is the only change needed for PostgreSQL.
"""
from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import get_settings

settings = get_settings()

connect_args = {}
if settings.database_url.startswith("sqlite"):
    # Required for SQLite + FastAPI's threaded request handling
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=connect_args, echo=False)


# Enforce foreign keys on SQLite (off by default)
if settings.database_url.startswith("sqlite"):

    @event.listens_for(engine, "connect")
    def _set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """FastAPI dependency that yields a scoped session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
