from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from app.database import Base

class Inquiry(Base):
    __tablename__ = "inquiries"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(String, nullable=False)
    course_name = Column(String, nullable=False)
    status = Column(String, default="new")  # new, contacted, qualified, payment_pending, enrolled
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())