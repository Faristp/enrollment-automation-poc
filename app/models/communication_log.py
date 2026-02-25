from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base

class CommunicationLog(Base):
    __tablename__ = "communication_logs"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, nullable=False)
    inquiry_id = Column(Integer, nullable=True)
    channel = Column(String, nullable=False)  # email, sms, whatsapp
    email_type = Column(String, nullable=False)  # inquiry_confirmation, payment_reminder, enrollment_confirmation
    recipient = Column(String, nullable=False)  # email address or phone
    status = Column(String, default="pending")  # pending, sent, failed
    message_id = Column(String, nullable=True)  # SendGrid message ID
    error_message = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    sent_at = Column(DateTime, nullable=True)