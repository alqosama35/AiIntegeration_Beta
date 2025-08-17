from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from datetime import datetime
from typing import List, Optional
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

app = FastAPI(title="FastAPI WhatsApp Message & Webhook API", version="1.0.0", description="API for sending WhatsApp messages and handling webhooks with Gemini AI")

# Initialize Gemini client
try:
    # Get the API key from environment variable
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if gemini_api_key:
        client = genai.Client(api_key=gemini_api_key)
        GEMINI_AVAILABLE = True
        print("Gemini client initialized successfully")
    else:
        client = None
        GEMINI_AVAILABLE = False
        print("GEMINI_API_KEY not found in environment variables")
except Exception as e:
    client = None
    GEMINI_AVAILABLE = False
    print(f"Gemini client initialization failed: {e}")

# Simple data models
class WhatsAppMessage(BaseModel):
    text: str
    phone_number: str  # WhatsApp phone number
    sender: Optional[str] = None

class MessageResponse(BaseModel):
    id: int
    text: str
    phone_number: str
    sender: Optional[str]
    timestamp: str
    status: str = "sent"  # sent, delivered, read

class AIRequest(BaseModel):
    question: str

class AdvancedAIRequest(BaseModel):
    question: str
    thinking_budget: int = 10000  # Default thinking budget
    disable_thinking: bool = False

# In-memory storage (simple lists)
messages = []
message_counter = 0

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI WhatsApp Message & Webhook API with Gemini AI", 
        "endpoints": ["/messages", "/send", "/ai", "/ai/advanced", "/webhook"], 
        "description": "Send WhatsApp messages via API with real Gemini AI integration",
        "gemini_status": "Available" if GEMINI_AVAILABLE else "Not configured"
    }

@app.get("/messages", response_model=List[MessageResponse])
def get_messages():
    """Get all messages"""
    return messages

@app.post("/send", response_model=MessageResponse)
def send_whatsapp_message(message: WhatsAppMessage):
    """Send a WhatsApp message"""
    global message_counter
    message_counter += 1
    
    # Simulate WhatsApp message sending
    new_message = MessageResponse(
        id=message_counter,
        text=message.text,
        phone_number=message.phone_number,
        sender=message.sender or "Unknown",
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        status="sent"
    )
    
    messages.append(new_message)
    return new_message

@app.post("/webhook")
def receive_webhook(data: dict):
    """Simple webhook receiver"""
    return {
        "status": "received", 
        "data": data, 
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

@app.post("/ai")
def ask_gemini_ai(request: AIRequest):
    """Chat with Google Gemini AI"""
    try:
        if not GEMINI_AVAILABLE or not client:
            # Fallback response when Gemini is not available
            return {
                "question": request.question,
                "answer": "⚠️ Gemini AI is not configured. Please set the GEMINI_API_KEY environment variable.",
                "source": "fallback",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        
        # Use Gemini 2.5 Flash model to generate content
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=request.question
        )
        
        return {
            "question": request.question,
            "answer": response.text,
            "source": "gemini-2.5-flash",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
    except Exception as e:
        # Fallback to error response if Gemini fails
        return {
            "question": request.question,
            "answer": f"Sorry, I encountered an error while processing your request: {str(e)}",
            "source": "error_fallback",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error": str(e)
        }

@app.post("/ai/advanced")
def ask_gemini_ai_advanced(request: AdvancedAIRequest):
    """Chat with Google Gemini AI with advanced configuration"""
    try:
        if not GEMINI_AVAILABLE or not client:
            return {
                "question": request.question,
                "answer": "⚠️ Gemini AI is not configured. Please set the GEMINI_API_KEY environment variable.",
                "source": "fallback",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        
        # Configure thinking budget
        thinking_budget = 0 if request.disable_thinking else request.thinking_budget
        
        # Use Gemini 2.5 Flash model with thinking configuration
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=request.question,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=thinking_budget)
            )
        )
        
        return {
            "question": request.question,
            "answer": response.text,
            "source": "gemini-2.5-flash-advanced",
            "thinking_budget": thinking_budget,
            "thinking_disabled": request.disable_thinking,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
    except Exception as e:
        return {
            "question": request.question,
            "answer": f"Sorry, I encountered an error while processing your request: {str(e)}",
            "source": "error_fallback",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error": str(e)
        }

@app.delete("/clear")
def clear_messages():
    """Clear all messages"""
    global messages, message_counter
    messages = []
    message_counter = 0
    return {"status": "cleared"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
