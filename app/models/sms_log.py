from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class SMSLog(Base):
    __tablename__ = "sms_logs"

    id = Column(Integer, primary_key=True, index=True)
    masked_phone = Column(String, nullable=False)
    original_message_preview = Column(String, nullable=False)
    ai_response_preview = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
