from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from app.database import Base

class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    payment_id = Column(Integer, ForeignKey("payments.id"), nullable=True)
    course_id = Column(String, nullable=False)
    status = Column(String, default="active")  # active, completed, cancelled
    enrolled_at = Column(DateTime, server_default=func.now())