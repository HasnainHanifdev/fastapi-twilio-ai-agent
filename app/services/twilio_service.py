from sqlalchemy.orm import Session
from app.core.security import mask_phone_number, mask_message_content
from app.services import ollama_service
from app.models.sms_log import SMSLog

async def generate_initial_response(from_number: str, body: str, db: Session) -> str:
    """
    Business logic for handling an incoming SMS.
    Uses AI to generate a dynamic response and saves to the database.
    """
    # 1. Secure Logging
    masked_phone = mask_phone_number(from_number)
    masked_msg = mask_message_content(body)
    print(f"[SECURE LOG] Incoming SMS from {masked_phone}: {masked_msg}")

    # 2. Get AI Response
    ai_reply = await ollama_service.get_ai_response(body)
    print(f"[SECURE LOG] AI generated reply: {mask_message_content(ai_reply)}")

    # 3. Save to Database
    log_entry = SMSLog(
        masked_phone=masked_phone,
        original_message_preview=body[:100],  # Truncate for security
        ai_response_preview=ai_reply[:100]
    )
    db.add(log_entry)
    db.commit()

    # 4. Generate TwiML
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{ai_reply}</Message>
</Response>"""
    
    return twiml
