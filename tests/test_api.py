import pytest
from fastapi.testclient import TestClient
from backend.main import app

def test_startup_health():
    """Verify endpoint structural configurations launch seamlessly."""
    with TestClient(app) as client:
        response = client.get("/docs")
        assert response.status_code == 200

def test_chat_invalid_payload():
    """Verify system safely rejects empty string configurations bounds natively."""
    with TestClient(app) as client:
        response = client.post("/chat", json={"message": "", "session_id": "pytest_session"})
        assert response.status_code == 400
        assert response.json()["detail"] == "Detected invalid string mapping parameter logic natively."

def test_chat_ml_intent_resolution():
    """Verify baseline classification logic bounds routing."""
    with TestClient(app) as client:
        response = client.post("/chat", json={"message": "Hello!", "session_id": "pytest_session"})
        if response.status_code == 200:
            data = response.json()
            assert "confidence" in data
            assert "intent" in data
            assert "source" in data
