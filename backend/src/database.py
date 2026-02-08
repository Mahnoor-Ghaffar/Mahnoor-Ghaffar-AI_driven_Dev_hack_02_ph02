# Try to import real SQLModel, fall back to fake implementation if not available
try:
    from sqlmodel import create_engine, Session
    print("Using real SQLModel")
except ImportError:
    print("SQLModel not available, attempting to use fake implementation...")
    try:
        from .fakesqlmodel import create_engine, Session
    except ImportError:
        print("Could not import fakesqlmodel either")
        # Create minimal implementations
        class Session:
            def __enter__(self):
                return self
            def __exit__(self, exc_type, exc_val, exc_tb):
                pass
        def create_engine(url, **kwargs):
            class MockEngine:
                pass
            return MockEngine()

from typing import Generator
import os

# Get database URL from environment or use default
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine with appropriate settings for SQLite
if DATABASE_URL.startswith("sqlite"):
    # SQLite-specific settings
    engine = create_engine(
        DATABASE_URL,
        echo=True,
        connect_args={"check_same_thread": False}  # Required for SQLite
    )
else:
    # PostgreSQL-specific settings with connection pooling
    try:
        from sqlalchemy.pool import QueuePool
        engine = create_engine(
            DATABASE_URL,
            echo=True,
            poolclass=QueuePool,
            pool_size=10,
            max_overflow=20,
            pool_pre_ping=True,  # Verify connections before use
            pool_recycle=300,    # Recycle connections after 5 minutes
        )
    except ImportError:
        print("SQLAlchemy not available, using basic engine")
        engine = create_engine(DATABASE_URL)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session