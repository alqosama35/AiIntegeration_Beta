#!/usr/bin/env python3
"""
Demo script to test th    # Test 5: Test Gemini AI responses
    print("\n5. Testing Gemini AI responses...")
    questions = [
        "Explain how AI works in a few words",
        "What is the capital of France?", 
        "Tell me a joke about programming",
        "How do WhatsApp APIs work?"
    ]
    
    for question in questions:
        print(f"\nQ: {question}")
        response = requests.post(f"{BASE_URL}/ai", json={"question": question})
        if response.status_code == 200:
            ai_response = response.json()
            print(f"A: {ai_response['answer']}")
            print(f"Source: {ai_response['source']} | Time: {ai_response['timestamp']}")
        else:
            print(f"Error: {response.status_code}")
    
    # Test 6: Test Advanced Gemini AI with thinking disabled
    print("\n6. Testing Advanced Gemini AI (thinking disabled)...")
    advanced_request = {
        "question": "Explain quantum computing in simple terms",
        "disable_thinking": True
    }
    response = requests.post(f"{BASE_URL}/ai/advanced", json=advanced_request)
    if response.status_code == 200:
        ai_response = response.json()
        print(f"Q: {advanced_request['question']}")
        print(f"A: {ai_response['answer']}")
        print(f"Source: {ai_response['source']} | Thinking disabled: {ai_response['thinking_disabled']}")
    else:
        print(f"Error: {response.status_code}")WhatsApp API application
Run this while the API is running to see all endpoints in action
"""

import requests
import json
import time

BASE_URL = "http://localhost:8001"  # Use port 8001 where Docker container is running

def test_api():
    print("� Testing FastAPI WhatsApp API Application")
    print("=" * 45)
    
    # Test 1: Home page
    print("\n1. Testing home page...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 2: Send WhatsApp messages
    print("\n2. Sending WhatsApp messages...")
    whatsapp_messages = [
        {"text": "Hello from Alice! 👋", "phone_number": "+1234567890", "sender": "Alice"},
        {"text": "Hi there from Bob! 😊", "phone_number": "+1987654321", "sender": "Bob"},
        {"text": "Good morning everyone! ☀️", "phone_number": "+1555123456", "sender": "Charlie"}
    ]
    
    for msg in whatsapp_messages:
        response = requests.post(f"{BASE_URL}/send", json=msg)
        print(f"Sent to {msg['phone_number']}: {msg['text']} | Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"  ✅ Message ID: {result['id']}, Status: {result['status']}")
    
    # Test 3: Get all WhatsApp messages
    print("\n3. Getting all WhatsApp messages...")
    response = requests.get(f"{BASE_URL}/messages")
    print(f"Status: {response.status_code}")
    for msg in response.json():
        print(f"  📱 {msg['id']}: {msg['sender']} ({msg['phone_number']}) - {msg['text']} ({msg['timestamp']}) [{msg['status']}]")
    
    # Test 4: Test WhatsApp webhook
    print("\n4. Testing WhatsApp webhook...")
    webhook_data = {"event": "message_delivered", "phone_number": "+1234567890", "message_id": "12345", "status": "delivered"}
    response = requests.post(f"{BASE_URL}/webhook", json=webhook_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 5: Test AI
    print("\n5. Testing AI responses...")
    questions = ["hello", "what's the weather?", "what time is it?", "how are you?"]
    
    for question in questions:
        response = requests.post(f"{BASE_URL}/ai", json={"question": question})
        ai_response = response.json()
        print(f"Q: {question}")
        print(f"A: {ai_response['answer']}")
        print()
    
    print("✅ All WhatsApp API tests completed!")
    print("\n📱 Visit http://localhost:8000/docs for interactive API documentation")
    print("💡 To start API: uvicorn app.main:app --reload")
    print("📞 Send WhatsApp messages via POST /send with phone_number and text")
    print("🤖 Chat with Gemini AI via POST /ai or /ai/advanced")
    print("🔑 Set GEMINI_API_KEY in .env file for real AI responses")

if __name__ == "__main__":
    try:
        test_api()
    except requests.ConnectionError:
        print("❌ Error: Could not connect to API.")
        print("💡 Start the API first: uvicorn app.main:app --reload")
    except Exception as e:
        print(f"❌ Error: {e}")
