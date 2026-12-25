from dotenv import load_dotenv
load_dotenv()  # This loads the variables from the .env file into the system

from fastapi import FastAPI
from app.routers import webhook

app = FastAPI(title="AI Missed Call Recovery Agent")

app.include_router(webhook.router)

@app.get("/")
def read_root():
    return {"message": "AI Agent is running and ready for webhooks."}
