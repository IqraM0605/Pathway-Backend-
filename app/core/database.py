from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from .config import settings


def _patch_url(url: str) -> str:
    """Ensure pg8000 is used as the PostgreSQL driver (pure Python, no DLL)."""
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+pg8000://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+pg8000://", 1)
    # SQLite URLs are returned as-is
    if url.startswith("sqlite://"):
        return url
    return url


engine = create_engine(
    _patch_url(settings.database_url),
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Create all tables. Called on app startup."""
    from ..models import user, pathway, job  # noqa: F401
    Base.metadata.create_all(bind=engine)
