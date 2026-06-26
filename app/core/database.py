import glob
import os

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


def _apply_sql_migrations() -> None:
    """Apply raw SQL migrations from the migrations directory."""
    migrations_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../migrations"))
    if not os.path.isdir(migrations_dir):
        return

    for sql_file in sorted(glob.glob(os.path.join(migrations_dir, "*.sql"))):
        with open(sql_file, encoding="utf-8") as handle:
            sql = handle.read().strip()
        if not sql:
            continue

        with engine.begin() as conn:
            for statement in [stmt.strip() for stmt in sql.split(";") if stmt.strip()]:
                conn.exec_driver_sql(statement)


def init_db():
    """Create all tables and apply SQL migrations. Called on app startup."""
    from ..models import user, pathway, job  # noqa: F401
    Base.metadata.create_all(bind=engine)
    _apply_sql_migrations()
