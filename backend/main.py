import json
import os
import random
import logging
import sys
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

# Ensure backend directory mapped to Python pathing environments
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.preprocess import preprocess_text
from backend.model import IntentClassifier
from backend.utils import context_manager
from backend.llm_fallback import generate_llm_response
from backend.database import engine, Base, get_db
from backend.config import settings

# Create database tables mapped safely across instantiation boundaries 
Base.metadata.create_all(bind=engine)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - V2 Hybrid Endpoint - %(levelname)s - %(message)s')
logger = logging.getLogger("ConvoAI Backend Async API")

app = FastAPI(title="ConvoAI V2 Enterprise Endpoints")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

INTENTS_PATH = os.path.join(os.path.dirname(__file__), "intents.json")

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_session_v2"

class ChatResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    source: str

classifier = None
intents_dict = {}

@app.on_event("startup")
def startup_event():
    global classifier, intents_dict
    
    logger.info("Initializing V2 Generation API endpoint routines...")
    
    try:
        if os.path.exists(INTENTS_PATH):
            with open(INTENTS_PATH, "r") as f:
                data = json.load(f)
                for intent in data.get("intents", []):
                    intents_dict[intent["intent"]] = intent["responses"]
    except Exception as e:
        logger.error(f"Failed mapping json natively arrays safely: {e}")
        
    classifier = IntentClassifier()
    try:
        classifier.load_model()
        logger.info("ML Classification matrix initialized securely mapped locally.")
    except Exception as e:
        logger.warning(f"Failed to access local ML mapped matrices logic limits: {e}")

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest, db: Session = Depends(get_db)):
    if not classifier or not classifier.pipeline:
        raise HTTPException(status_code=500, detail="Predictive model mapping framework unresolved successfully natively.")
        
    user_message = req.message
    if not user_message.strip():
        raise HTTPException(status_code=400, detail="Detected invalid string mapping parameter logic natively.")
        
    try:
        processed_text = preprocess_text(user_message)
        intent, confidence = classifier.predict(processed_text)
        
        source = "ML"
        bot_response = ""
        
        if confidence < settings.confidence_threshold:
            logger.info(f"Targeting logic executing LLM generations mapping variables asynchronously (< {settings.confidence_threshold})")
            source = "LLM"
            
            history = context_manager.get_history(db, req.session_id)
            
            # Using new non-blocking I/O routing
            bot_response = await generate_llm_response(user_message, history)
            intent = "llm_fallback"
        else:
            logger.info(f"Native configuration resolving rules mapped boundaries correctly (> {settings.confidence_threshold})")
            responses = intents_dict.get(intent, ["Unmapped response resolution configuration errors correctly natively."])
            bot_response = random.choice(responses)

        # Database mapping values storing cleanly across dependencies pipelines
        context_manager.add_interaction(db, req.session_id, user_message, intent, bot_response, source, float(confidence))
        
        return ChatResponse(
            response=bot_response,
            intent=intent,
            confidence=float(confidence),
            source=source
        )
        
    except Exception as e:
        logger.error(f"Exception logic throwing internal resolution matrix safely mapping to outputs accurately: {e}")
        raise HTTPException(status_code=500, detail="Systematic execution exception handled safely internally.")
