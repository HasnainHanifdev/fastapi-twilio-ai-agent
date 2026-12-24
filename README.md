# 🤖 AI Missed Call Recovery Agent 

[![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Twilio](https://img.shields.io/badge/Twilio-F22F46?logo=twilio)](https://www.twilio.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black?logo=ollama)](https://ollama.com/)

> **An enterprise-grade, asynchronous webhook handler that catches missed calls and texts for service businesses (HVAC, Plumbing, Auto Repair) and instantly replies using a locally-hosted AI.**

---

## 💼 Business Impact & ROI
Why do service businesses need this?
- **Stop Bleeding Revenue:** 62% of calls to service businesses go unanswered. This bot captures 100% of missed leads instantly.
- **Zero AI API Costs:** By leveraging local LLMs (Ollama), businesses pay $0 in OpenAI/Anthropic API fees, regardless of call volume.
- **Enterprise Security:** Built-in PII masking ensures customer phone numbers are never exposed in server logs, ensuring GDPR/CCPA compliance.

---

## 🚀 Key Features
- **Layered Architecture:** Strict separation of Routers, Services, and Core Security for maintainability.
- **Zero-Cost AI Inference:** Uses local Ollama (Qwen 2.5) instead of expensive cloud APIs.
- **PII Data Masking:** Automatically redacts sensitive data in server logs.
- **TwiML Compliant:** Returns perfectly formatted XML responses for seamless Twilio integration.
- **Graceful Fallbacks:** If the AI engine times out, the system automatically routes to a safe, professional SMS fallback so the customer is never ignored.
- **Test-Driven Development:** Includes comprehensive `pytest` suites for both unit and integration testing.

---

## 🛠️ Tech Stack
- **Backend Framework:** FastAPI (Python 3.12+)
- **AI Engine:** Ollama (Qwen 2.5)
- **Testing:** Pytest, Httpx
- **Telephony:** Twilio Webhooks (TwiML)

---

## 📁 Project Structure
```text
fastapi-twilio-ai-agent/
├── app/
│   ├── core/           # Security & PII masking utilities
│   ├── routers/        # FastAPI webhook endpoints
│   ├── services/       # Business logic & Ollama integration
│   └── main.py         # Application entry point
├── tests/              # Pytest unit and integration tests
├── .gitignore          # Protects venv and environment variables
└── requirements.txt    # Python dependencies
```

---

## 🔌 API Reference

### `POST /webhook/incoming-sms`
Receives incoming SMS webhooks from Twilio and returns a TwiML XML response.

**Request Format:** `application/x-www-form-urlencoded`

| Parameter | Type   | Description                  |
|-----------|--------|------------------------------|
| `From`    | string | The customer's phone number. |
| `Body`    | string | The text message content.    |

**Actual Production Response:** `application/xml`
```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>Thank you for contacting us. A human dispatcher will call you back shortly.</Message>
</Response>
```

---

## 📦 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/HasnainHanifdev/fastapi-twilio-ai-agent.git
cd fastapi-twilio-ai-agent
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the local AI engine
Ensure Ollama is running locally with the Qwen 2.5 model:
```bash
ollama pull qwen2.5
ollama serve
```

### 5. Run the FastAPI server
```bash
uvicorn app.main:app --reload
```
*The server will start at `http://127.0.0.1:8000`. You can view the interactive API docs at `http://127.0.0.1:8000/docs`.*

---

## 🧪 Testing

This project follows Test-Driven Development (TDD). Run the full test suite to verify security masking, API validation, and webhook responses:

```bash
pytest tests/ -v
```

---

## 🤝 Contributing & Contact
Built with precision by **Hasnain Hanif**. 
For enterprise integrations, custom AI agent development, or consulting, feel free to reach out via my Upwork profile or GitHub.

© 2026 Hasnain Hanif. All rights reserved.
