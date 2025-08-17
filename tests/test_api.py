import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "FastAPI WhatsApp Message & Webhook API" in response.json()["message"]

def test_send_message():
    whatsapp_message = {"text": "Hello World", "phone_number": "+1234567890", "sender": "Alice"}
    response = client.post("/send", json=whatsapp_message)
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Hello World"
    assert data["phone_number"] == "+1234567890"
    assert data["sender"] == "Alice"
    assert data["status"] == "sent"
    assert data["id"] == 1

def test_get_messages():
    response = client.get("/messages")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_webhook():
    webhook_data = {"event": "message_delivered", "phone_number": "+1234567890", "message_id": "12345"}
    response = client.post("/webhook", json=webhook_data)
    assert response.status_code == 200
    assert response.json()["status"] == "received"

def test_ai():
    ai_request = {"question": "hello"}
    response = client.post("/ai", json=ai_request)
    assert response.status_code == 200
    data = response.json()
    # Test that we get a real AI response with expected fields
    assert "answer" in data
    assert "source" in data
    assert "timestamp" in data
    assert len(data["answer"]) > 0  # Should have some response
    # Check if it's a real Gemini response or fallback
    assert data["source"] in ["gemini-2.5-flash", "fallback", "error_fallback"]

def test_clear():
    response = client.delete("/clear")
    assert response.status_code == 200
    assert response.json()["status"] == "cleared"
