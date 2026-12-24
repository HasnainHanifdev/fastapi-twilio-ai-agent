from app.core.security import mask_phone_number, mask_message_content
from app.services import ollama_service

async def generate_initial_response(from_number: str, body: str) -> str:
    """
    Business logic for handling an incoming SMS.
    Uses AI to generate a dynamic response.
    """
    # 1. Secure Logging
    masked_phone = mask_phone_number(from_number)
    masked_msg = mask_message_content(body)
    print(f"[SECURE LOG] Incoming SMS from {masked_phone}: {masked_msg}")

    # 2. Get AI Response
    ai_reply = await ollama_service.get_ai_response(body)
    print(f"[SECURE LOG] AI generated reply: {mask_message_content(ai_reply)}")

    # 3. Generate TwiML (Twilio Markup Language)
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Message>{ai_reply}</Message>
    </Response>"""
    
    return twiml
