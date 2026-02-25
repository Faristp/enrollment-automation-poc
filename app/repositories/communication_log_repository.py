from sqlalchemy.orm import Session
from app.models.communication_log import CommunicationLog
from datetime import datetime

class CommunicationLogRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, student_id: int, inquiry_id: int, channel: str, email_type: str, recipient: str) -> CommunicationLog:
        """Create a communication log entry"""
        log = CommunicationLog(
            student_id=student_id,
            inquiry_id=inquiry_id,
            channel=channel,
            email_type=email_type,
            recipient=recipient,
            status="pending"
        )
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    def update_sent(self, log_id: int, message_id: str) -> CommunicationLog:
        """Mark log as sent"""
        log = self.db.query(CommunicationLog).filter(CommunicationLog.id == log_id).first()
        if log:
            log.status = "sent"
            log.message_id = message_id
            log.sent_at = datetime.utcnow()
            self.db.commit()
            self.db.refresh(log)
        return log

    def update_failed(self, log_id: int, error_message: str) -> CommunicationLog:
        """Mark log as failed"""
        log = self.db.query(CommunicationLog).filter(CommunicationLog.id == log_id).first()
        if log:
            log.status = "failed"
            log.error_message = error_message
            self.db.commit()
            self.db.refresh(log)
        return log

    def get_by_student_id(self, student_id: int):
        """Get all communications for a student"""
        return self.db.query(CommunicationLog).filter(CommunicationLog.student_id == student_id).all()