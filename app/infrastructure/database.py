from sqlmodel import SQLModel, create_engine, Session
from config import settings

# Create database engine
if "sqlite" in settings.database_url:
    engine = create_engine(
        settings.database_url,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(settings.database_url)


def create_db_and_tables():
    """Create database tables"""
    SQLModel.metadata.create_all(engine)


def get_db():
    """Dependency to get database session"""
    with Session(engine) as session:
        yield session
