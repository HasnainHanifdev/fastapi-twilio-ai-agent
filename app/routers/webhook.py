from fastapi import APIRouter, Form
from fastapi.responses import Response
from app.services import twilio_service

router = APIRouter()

@router.post("/webhook/incoming-sms")
async def handle_incoming_sms(
    From: str = Form(...),
    Body: str = Form(...)
):
    # Await the async service call
    twiml_response = await twilio_service.generate_initial_response(From, Body)
    
    return Response(content=twiml_response, media_type="application/xml")
