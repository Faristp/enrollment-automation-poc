from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.inquiry import InquiryCreate, InquiryResponse
from app.repositories.student_repository import StudentRepository
from app.repositories.inquiry_repository import InquiryRepository
from app.repositories.communication_log_repository import CommunicationLogRepository
from app.services.email_service import EmailService
from app.services.hubspot_service import HubSpotService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/inquiries", tags=["inquiries"])

@router.post("/submit", response_model=InquiryResponse)
def submit_inquiry(inquiry_data: InquiryCreate, db: Session = Depends(get_db)):
    """
    Submit a new inquiry
    - Creates/updates student
    - Creates inquiry record
    - Syncs to HubSpot
    - Sends confirmation email
    """
    try:
        # Initialize services
        student_repo = StudentRepository(db)
        inquiry_repo = InquiryRepository(db)
        comm_log_repo = CommunicationLogRepository(db)
        email_service = EmailService()
        hubspot_service = HubSpotService()
        
        # Check if student exists
        student = student_repo.get_by_email(inquiry_data.email)
        
        # Create student if doesn't exist
        if not student:
            student = student_repo.create(
                email=inquiry_data.email,
                name=inquiry_data.name,
                phone=inquiry_data.phone
            )
            logger.info(f"New student created: {student.id} - {inquiry_data.email}")
        
        # Create inquiry
        inquiry = inquiry_repo.create(
            student_id=student.id,
            course_id=inquiry_data.course_id,
            course_name=inquiry_data.course_name
        )
        logger.info(f"New inquiry created: {inquiry.id}")
        
        # Sync to HubSpot
        first_name = inquiry_data.name.split()[0] if inquiry_data.name else "Student"
        last_name = " ".join(inquiry_data.name.split()[1:]) if len(inquiry_data.name.split()) > 1 else "Inquiry"
        
        hubspot_contact = hubspot_service.create_or_update_contact(
            email=inquiry_data.email,
            first_name=first_name,
            last_name=last_name,
            phone=inquiry_data.phone
        )
        
        if hubspot_contact.get("success"):
            contact_id = hubspot_contact.get("contact_id")
            student_repo.update_hubspot_id(student.id, contact_id)
            logger.info(f"HubSpot contact synced: {contact_id}")
            
            # Create deal in HubSpot
            hubspot_deal = hubspot_service.create_deal(
                contact_id=contact_id,
                deal_name=f"Enrollment: {inquiry_data.course_name}",
                course_name=inquiry_data.course_name,
                amount=0  # We'll add amount during payment
            )
            
            if hubspot_deal.get("success"):
                logger.info(f"HubSpot deal created: {hubspot_deal.get('deal_id')}")
        else:
            logger.warning(f"Failed to sync to HubSpot: {hubspot_contact.get('error')}")
        
        # Send confirmation email
        email_result = email_service.send_inquiry_confirmation(
            to_email=inquiry_data.email,
            student_name=first_name,
            course_name=inquiry_data.course_name
        )
        
        # Log communication
        comm_log = comm_log_repo.create(
            student_id=student.id,
            inquiry_id=inquiry.id,
            channel="email",
            email_type="inquiry_confirmation",
            recipient=inquiry_data.email
        )
        
        if email_result.get("success"):
            comm_log_repo.update_sent(comm_log.id, email_result.get("message_id"))
            logger.info(f"Confirmation email sent to {inquiry_data.email}")
        else:
            comm_log_repo.update_failed(comm_log.id, email_result.get("error"))
            logger.error(f"Failed to send confirmation email: {email_result.get('error')}")
        
        return inquiry
        
    except Exception as e:
        logger.error(f"Error in submit_inquiry: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{inquiry_id}", response_model=InquiryResponse)
def get_inquiry(inquiry_id: int, db: Session = Depends(get_db)):
    """
    Get inquiry details by ID
    """
    inquiry_repo = InquiryRepository(db)
    inquiry = inquiry_repo.get_by_id(inquiry_id)
    
    if not inquiry:
        raise HTTPException(status_code=404, detail="Inquiry not found")
    
    return inquiry