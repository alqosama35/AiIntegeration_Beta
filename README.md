# FastAPI WhatsApp Message API with Gemini AI

A modern FastAPI application for WhatsApp message management with webhook integration and **real Google Gemini AI** chat functionality.

## Features

- **WhatsApp Messaging** - Send messages to phone numbers with delivery tracking
- **Message Management** - Store and retrieve WhatsApp messages with status
- **Webhook Receiver** - Accept delivery status updates and webhook events
- **🤖 Real Gemini AI Integration** - Chat with Google's Gemini 2.5 Flash model
- **Advanced AI Configuration** - Control thinking budget and response quality
- **Auto Documentation** - Built-in Swagger UI and ReDoc
- **Docker Ready** - Containerized for easy deployment
- **Fully Tested** - Complete test suite with pytest

## Quick Start

### Prerequisites
- Python 3.11+
- pip
- Google Gemini API key (get free at [Google AI Studio](https://ai.google.dev/))
- Docker (optional)

### Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Set up your Gemini API key
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Start the API
uvicorn app.main:app --reload

# Run tests
pytest tests/ -v
```

The API will be available at `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API information and Gemini status |
| `POST` | `/send` | Send WhatsApp message to phone number |
| `GET` | `/messages` | Get all WhatsApp messages with status |
| `POST` | `/webhook` | Receive WhatsApp delivery status webhooks |
| `POST` | `/ai` | Chat with Google Gemini AI |
| `POST` | `/ai/advanced` | Advanced Gemini AI with thinking configuration |
| `DELETE` | `/clear` | Clear all messages |

### Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Usage Examples

### Send a WhatsApp Message
```bash
curl -X POST "http://localhost:8000/send" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello from WhatsApp API! 👋",
    "phone_number": "+1234567890",
    "sender": "Alice"
  }'
```

**Response:**
```json
{
  "id": 1,
  "text": "Hello from WhatsApp API! 👋",
  "phone_number": "+1234567890",
  "sender": "Alice",
  "timestamp": "2025-08-17 14:45:38",
  "status": "sent"
}
```

### Get All Messages
```bash
curl "http://localhost:8000/messages"
```

### Send a Delivery Status Webhook
```bash
curl -X POST "http://localhost:8000/webhook" \
  -H "Content-Type: application/json" \
  -d '{
    "event": "message_delivered",
    "phone_number": "+1234567890",
    "message_id": "12345",
    "status": "delivered"
  }'
```

### Chat with Gemini AI
```bash
curl -X POST "http://localhost:8000/ai" \
  -H "Content-Type: application/json" \
  -d '{"question": "Explain how AI works in a few words"}'
```

**Response:**
```json
{
  "question": "Explain how AI works in a few words",
  "answer": "AI uses algorithms and data to learn patterns and make predictions or decisions, mimicking human intelligence.",
  "source": "gemini-2.5-flash",
  "timestamp": "2025-08-17 14:45:38"
}
```

### Advanced Gemini AI (with thinking disabled for faster responses)
```bash
curl -X POST "http://localhost:8000/ai/advanced" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is quantum computing?",
    "disable_thinking": true
  }'
```

**Response:**
```json
{
  "question": "What is quantum computing?",
  "answer": "Quantum computing uses quantum mechanical phenomena to process information...",
  "source": "gemini-2.5-flash-advanced",
  "thinking_budget": 0,
  "thinking_disabled": true,
  "timestamp": "2025-08-17 14:45:38"
}
```

## Testing

Run the test suite:
```bash
pytest tests/ -v
```

All tests should pass with 100% coverage.

## Docker

### Using Docker Compose (Recommended)
```bash
# Set up environment variables first
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Build and run the container
docker compose up --build

# Run in background
docker compose up -d

# Stop the container
docker compose down
```

The API will be available at `http://localhost:8000`

### Manual Docker Build
```bash
# Build the image
docker build -t fastapi-whatsapp-gemini-api .

# Run the container with environment variables
docker run -p 8000:8000 \
  -e GEMINI_API_KEY=your_api_key_here \
  fastapi-whatsapp-gemini-api
```

## Project Structure

```
├── app/
│   ├── __init__.py
│   └── main.py          # Main WhatsApp API with Gemini AI
├── tests/
│   ├── __init__.py
│   └── test_api.py      # Comprehensive test suite
├── demo.py             # Demo script with Gemini AI examples
├── docker-compose.yml  # Docker Compose configuration
├── Dockerfile          # Docker configuration
├── .env.example        # Environment variables template
├── .env                # Your API keys (create from .env.example)
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Data Models

### WhatsApp Message
```python
{
  "text": "string",           # Message content
  "phone_number": "string",   # WhatsApp phone number (+1234567890)
  "sender": "string"          # Sender name
}
```

### AI Request
```python
{
  "question": "string"        # Question for Gemini AI
}
```

### Advanced AI Request
```python
{
  "question": "string",       # Question for Gemini AI
  "thinking_budget": 10000,   # Thinking budget (0 to disable)
  "disable_thinking": false   # Quick toggle to disable thinking
}
```

### AI Response
```python
{
  "question": "string",       # Original question
  "answer": "string",         # Gemini AI response
  "source": "gemini-2.5-flash", # AI model used
  "timestamp": "string",      # Response timestamp
  "thinking_budget": 10000,   # Used thinking budget (advanced only)
  "thinking_disabled": false  # Thinking status (advanced only)
}
```

## Technology Stack

- **FastAPI** - Modern web framework for APIs with automatic documentation
- **Google Gemini AI** - Real AI integration with Gemini 2.5 Flash model
- **Pydantic** - Data validation and serialization for WhatsApp message models
- **pytest** - Testing framework with 6 comprehensive tests
- **Uvicorn** - ASGI server for production deployment
- **Docker** - Containerization with health checks
- **python-dotenv** - Environment variable management

## Development

### Running the Demo
```bash
# Start the API first
uvicorn app.main:app --reload

# In another terminal, run the demo
python demo.py
```

The demo script will:
- ✅ Test all API endpoints
- 📱 Send sample WhatsApp messages
- 🔗 Test webhook functionality
- 🤖 Demonstrate **real Gemini AI** chat features
- 🧠 Test advanced AI with thinking configuration

### Key Features
- **Real Google Gemini AI** responses (not mocked!)
- **Advanced AI configuration** with thinking budget control
- Phone number validation for WhatsApp format
- Message status tracking (sent/delivered/read)
- Fallback responses when API key is not configured
- Comprehensive error handling
- Clean, modular code structure

## Environment Setup

1. **Get your Gemini API key** from [Google AI Studio](https://ai.google.dev/)
2. **Copy the environment template**: `cp .env.example .env`
3. **Add your API key** to `.env`:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```
4. **Restart the API** to load the new configuration

## Production Considerations

For production WhatsApp API deployment, consider adding:
- **Real WhatsApp Business API** integration for actual message sending
- **Database integration** (PostgreSQL/MongoDB) for message persistence
- **Authentication and authorization** for secure API access
- **Rate limiting** to prevent API abuse and manage Gemini API costs
- **Message encryption** for secure communication
- **Webhook signature verification** for authentic webhook events
- **Gemini API quota management** and cost monitoring
- **Caching** for frequently asked AI questions
- **Monitoring and logging** for operational insights
- **Environment-based configuration** for different deployment stages

## API Costs

- **Gemini API**: Check current pricing at [Google AI Pricing](https://ai.google.dev/pricing)
- **Free tier available** for development and testing
- **Production usage** will incur costs based on token usage

---

Built with FastAPI and **real Google Gemini AI** for modern WhatsApp messaging integration.
