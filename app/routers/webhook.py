from fastapi import APIRouter, Form, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session
from app.services import twilio_service
from app.core.database import get_db

router = APIRouter()

@router.post("/webhook/incoming-sms")
async def handle_incoming_sms(
    From: str = Form(...),
    Body: str = Form(...),
    db: Session = Depends(get_db)
):
    twiml_response = await twilio_service.generate_initial_response(From, Body, db)
    return Response(content=twiml_response, media_type="application/xml")
