from pydantic import BaseModel, EmailStr
from datetime import datetime

class InquiryCreate(BaseModel):
    email: EmailStr
    name: str
    phone: str
    course_id: str
    course_name: str

class InquiryResponse(BaseModel):
    id: int
    student_id: int
    course_id: str
    course_name: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True