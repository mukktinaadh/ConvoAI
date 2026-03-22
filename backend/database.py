from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from backend.config import settings

# Configure SQLite threading capabilities mapping exactly to FastAPIs requirement
engine = create_engine(
    settings.database_url, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Primary dependency injection function utilized across route queries
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
