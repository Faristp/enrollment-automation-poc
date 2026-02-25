from sqlalchemy.orm import Session
from app.models.inquiry import Inquiry

class InquiryRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, student_id: int, course_id: str, course_name: str) -> Inquiry:
        db_inquiry = Inquiry(
            student_id=student_id,
            course_id=course_id,
            course_name=course_name,
            status="new"
        )
        self.db.add(db_inquiry)
        self.db.commit()
        self.db.refresh(db_inquiry)
        return db_inquiry

    def get_by_id(self, inquiry_id: int) -> Inquiry:
        return self.db.query(Inquiry).filter(Inquiry.id == inquiry_id).first()

    def update_status(self, inquiry_id: int, status: str) -> Inquiry:
        inquiry = self.get_by_id(inquiry_id)
        if inquiry:
            inquiry.status = status
            self.db.commit()
            self.db.refresh(inquiry)
        return inquiry