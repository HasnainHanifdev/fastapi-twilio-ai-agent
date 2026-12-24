# AI Missed Call Recovery Agent (Twilio + FastAPI + Ollama)

An enterprise-grade, asynchronous webhook handler that catches missed calls/texts for service businesses (HVAC, Plumbing, Auto Repair) and instantly replies using a locally-hosted AI.

## 🚀 Key Features
- **Layered Architecture:** Strict separation of Routers, Services, and Core Security.
- **Zero-Cost AI Inference:** Uses local Ollama (Qwen 2.5) instead of expensive OpenAI APIs.
- **PII Data Masking:** Automatically redacts phone numbers and message content in server logs to ensure GDPR/CCPA compliance.
- **TwiML Compliant:** Returns perfectly formatted XML responses for Twilio.
- **Test-Driven:** Includes `pytest` suites for both unit and integration testing.

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python 3.12+)
- **AI Engine:** Ollama (Qwen 2.5)
- **Testing:** Pytest, Httpx
- **Telephony:** Twilio Webhooks

## 📦 Installation & Setup

1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
