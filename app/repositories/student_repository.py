from sqlalchemy.orm import Session
from app.models.student import Student

class StudentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, email: str, name: str, phone: str) -> Student:
        db_student = Student(email=email, name=name, phone=phone)
        self.db.add(db_student)
        self.db.commit()
        self.db.refresh(db_student)
        return db_student

    def get_by_email(self, email: str) -> Student:
        return self.db.query(Student).filter(Student.email == email).first()

    def get_by_id(self, student_id: int) -> Student:
        return self.db.query(Student).filter(Student.id == student_id).first()

    def update_hubspot_id(self, student_id: int, hubspot_contact_id: str) -> Student:
        """Update HubSpot contact ID"""
        student = self.get_by_id(student_id)
        if student:
            student.hubspot_contact_id = hubspot_contact_id
            self.db.commit()
            self.db.refresh(student)
        return student