import re
from typing import Optional

def mask_phone_number(phone_number: Optional[str]) -> str:
    """
    Masks a phone number for secure logging, keeping only the last 4 digits.
    Prevents PII leakage in server logs.
    """
    if not phone_number:
        return "Unknown"
    
    # Remove all non-digit characters (spaces, dashes, plus signs)
    digits = re.sub(r'\D', '', phone_number)
    
    if len(digits) < 4:
        return "***"
        
    # Return masked format: ***-***-1234
    return f"***-***-{digits[-4:]}"

def mask_message_content(message: Optional[str]) -> str:
    """
    Truncates and masks message content for secure logging.
    """
    if not message:
        return "No message"
    
    # Only log the first 20 characters for debugging, masking the rest
    if len(message) > 20:
        return f"{message[:20]}... [REDACTED]"
    return message
