from fastapi import FastAPI, Form, Depends
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware # <-- ADD THIS LINE
from sqlalchemy.orm import Session
from app.routers import webhook
from app.core.database import get_db

app = FastAPI(title="AI Missed-Call Recovery Agent")

# <-- ADD THIS BLOCK TO ALLOW BROWSER TESTS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (fine for this demo/portfolio)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

app.include_router(webhook.router)

@app.get("/")
def read_root():
    return {"message": "AI Agent is running and ready for webhooks."}
