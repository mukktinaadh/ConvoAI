from sqlalchemy import Column, Integer, String, Float, DateTime
from backend.database import Base
from datetime import datetime

class Interaction(Base):
    """
    SQLAlchemy table schema defining physical database structures tracking conversation histories permanently natively.
    """
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)      # Correlates chat windows mapped internally
    user_input = Column(String, nullable=False)
    intent = Column(String, nullable=False)
    confidence = Column(Float, nullable=True)     # Handles null inference parameters 
    response = Column(String, nullable=False)
    source = Column(String, nullable=False)       # ML or LLM
    timestamp = Column(DateTime, default=datetime.utcnow)
