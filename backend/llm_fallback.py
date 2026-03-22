import logging
import httpx
from typing import List, Dict
from backend.config import settings

logger = logging.getLogger("ConvoAI Backend (LLM Async I/O)")

def format_history(history: List[Dict[str, str]]) -> list:
    """Format conversation history mapped into Ollama Chat API"""
    messages = [
        {"role": "system", "content": "You are ConvoAI, a helpful, concise virtual assistant. Use Markdown actively formatting elements if needed."}
    ]
    for turn in history:
        if turn.get("user"):
            messages.append({"role": "user", "content": turn["user"]})
        if turn.get("response"):
            messages.append({"role": "assistant", "content": turn["response"]})
    return messages

async def generate_llm_response(user_input: str, conversation_history: List[Dict[str, str]]) -> str:
    """
    Generate an async response executing natively parallel unblocking requests across local instance targets.
    """
    messages = format_history(conversation_history)
    messages.append({"role": "user", "content": user_input})
    
    payload = {
        "model": settings.ollama_model,
        "messages": messages,
        "stream": False
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(settings.ollama_url, json=payload, timeout=60.0)
            response.raise_for_status()
            
            response_data = response.json()
            reply = response_data.get('message', {}).get('content', '')
            return reply.strip()
    except httpx.RequestError as e:
        logger.error(f"Failed resolving HTTP connection structures targeting: {settings.ollama_url}. Details: {e}")
        return "I'm having trouble connecting to my local LLM processor resolving boundaries. Please ensure native mappings are executing (`ollama run mistral`)."
    except httpx.HTTPStatusError as e:
        logger.error(f"Ollama returned internal logic bounding mapping errors: {e}")
        return "The local model architecture threw an error mapping context arrays."
    except Exception as e:
        logger.error(f"Unexpected generation loop exception logic natively: {e}")
        return "An internal system generation error halted path resolutions."
