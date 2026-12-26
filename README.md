# 🤖 AI Missed-Call Recovery Agent

A production-grade, cloud-native AI webhook handler built with FastAPI, designed to intercept customer inquiries, classify intent using LLMs, and automate lead triage with enterprise-level security.

## 🌐 Live Demo
- **API Endpoint**: `https://fastapi-twilio-ai-agent.fly.dev/webhook/incoming-sms`
- **Architecture**: Dockerized FastAPI + OpenRouter (Qwen 2.5) + Neon PostgreSQL

## 🏗️ System Architecture

\`\`\`mermaid
graph LR
    A[Twilio / Webhook Client] -->|POST x-www-form-urlencoded| B(Fly.io Cloud Host)
    B --> C{FastAPI App}
    C -->|Secure API Call| D[(OpenRouter LLM)]
    C -->|Persist Masked Logs| E[(Neon PostgreSQL)]
    C -->|Return TwiML XML| A
    
    style C fill:#009688,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#005792,stroke:#333,stroke-width:2px,color:#fff
\`\`\`

## 🛡️ Key Features (Senior Engineering Practices)
- **Zero-Trust PII Masking**: Phone numbers and message contents are automatically redacted in application logs to ensure compliance and data privacy.
- **Graceful Degradation**: If the AI provider experiences latency or fails, the system seamlessly falls back to a safe, predefined human-handoff response (no silent failures).
- **Cloud-Native Deployment**: Fully containerized with Docker (`python:3.12-slim`) and deployed via Fly.io, ensuring environment parity between local development and production.
- **Persistent Audit Trail**: All interactions are securely logged to a managed PostgreSQL database via SQLAlchemy ORM, with truncated previews for security.
- **CORS-Enabled Testing**: Includes middleware to allow secure, browser-based webhook simulation for portfolio demonstrations.

## 🚀 Local Development Setup

1. **Clone the repository**:
   \`\`\`bash
   git clone https://github.com/HasnainHanifdev/fastapi-twilio-ai-agent.git
   cd fastapi-twilio-ai-agent
   \`\`\`

2. **Create and activate a virtual environment**:
   \`\`\`bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   \`\`\`

3. **Install dependencies**:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Configure environment variables**:
   Create a \`.env\` file in the root directory:
   \`\`\`env
   OPENROUTER_API_KEY=sk-or-v1-your-key-here
   DATABASE_URL=postgresql://user:password@host:port/dbname?sslmode=require
   \`\`\`

5. **Run the application**:
   \`\`\`bash
   uvicorn app.main:app --reload
   \`\`\`

## 🧪 Testing the Webhook

Simulate an incoming SMS payload using \`curl\` or the included \`test_agent.html\` UI:
\`\`\`bash
curl -X POST http://127.0.0.1:8000/webhook/incoming-sms \\
-d "From=+15551234567" \\
-d "Body=My basement is flooding!"
\`\`\`

## 📜 License
MIT License. Built for educational and portfolio demonstration purposes.
