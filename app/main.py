from fastapi import FastAPI
from app.routers import webhook

app = FastAPI(title="Twilio Missed Call Recovery Agent")

# Include the webhook router
app.include_router(webhook.router)

@app.get("/")
def read_root():
    return {"message": "AI Agent is online and ready to catch missed calls."}
