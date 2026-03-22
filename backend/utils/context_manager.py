from sqlalchemy.orm import Session
from typing import List, Dict
from backend.models_db import Interaction

def add_interaction(db: Session, session_id: str, user_input: str, intent: str, response: str, source: str, confidence: float = None):
    """Adds a persistent execution log interacting functionally alongside SQLAlchemy Dependency Injections."""
    db_interaction = Interaction(
        session_id=session_id,
        user_input=user_input,
        intent=intent,
        confidence=confidence,
        response=response,
        source=source
    )
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

def get_history(db: Session, session_id: str, limit: int = 5) -> List[Dict[str, str]]:
    """Retrieve exactly recent mapping array from the Database schema."""
    interactions = db.query(Interaction).filter(Interaction.session_id == session_id).order_by(Interaction.timestamp.desc()).limit(limit).all()
    # Reverse to chronological mapping
    interactions.reverse()
    
    history = []
    for interaction in interactions:
        history.append({
            "user": interaction.user_input,
            "response": interaction.response
        })
    return history
