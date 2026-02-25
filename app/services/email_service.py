import resend
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self):
        resend.api_key = settings.RESEND_API_KEY
        self.from_email = settings.FROM_EMAIL

    def send_inquiry_confirmation(self, to_email: str, student_name: str, course_name: str) -> dict:
        """Send inquiry confirmation email"""
        try:
            html_content = f"""
            <html>
                <body style="font-family: Arial, sans-serif;">
                    <div style="max-width: 600px; margin: 0 auto;">
                        <h2 style="color: #667eea;">Thank You for Your Interest!</h2>
                        <p>Hi {student_name},</p>
                        <p>We've received your inquiry for <strong>{course_name}</strong>.</p>
                        <p>Our team will review your application and contact you within 24 hours with next steps.</p>
                        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                        <p style="color: #666; font-size: 12px;">
                            EdTech Enrollment System<br>
                            This is an automated message. Please do not reply.
                        </p>
                    </div>
                </body>
            </html>
            """
            
            response = resend.Emails.send({
                "from": self.from_email,
                "to": to_email,
                "subject": f"Welcome to {course_name}!",
                "html": html_content,
            })
            
            logger.info(f"Inquiry confirmation email sent to {to_email}")
            
            return {
                "success": True,
                "message_id": response.get("id"),
                "status_code": 200
            }
        
        except Exception as e:
            logger.error(f"Failed to send inquiry confirmation email: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def send_enrollment_confirmation(self, to_email: str, student_name: str, course_name: str) -> dict:
        """Send enrollment confirmation email"""
        try:
            html_content = f"""
            <html>
                <body style="font-family: Arial, sans-serif;">
                    <div style="max-width: 600px; margin: 0 auto;">
                        <h2 style="color: #667eea;">🎉 Enrollment Confirmed!</h2>
                        <p>Hi {student_name},</p>
                        <p>Your enrollment in <strong>{course_name}</strong> has been confirmed!</p>
                        <div style="background: #f0f4ff; padding: 15px; border-radius: 5px; margin: 20px 0;">
                            <p><strong>What's Next:</strong></p>
                            <ul style="margin: 10px 0; padding-left: 20px;">
                                <li>Check your email for course access details</li>
                                <li>Log in to your student dashboard</li>
                                <li>Review course syllabus and schedule</li>
                            </ul>
                        </div>
                        <p>If you have any questions, please contact our support team.</p>
                        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                        <p style="color: #666; font-size: 12px;">
                            EdTech Enrollment System<br>
                            This is an automated message. Please do not reply.
                        </p>
                    </div>
                </body>
            </html>
            """
            
            response = resend.Emails.send({
                "from": self.from_email,
                "to": to_email,
                "subject": f"Enrollment Confirmed - {course_name}",
                "html": html_content,
            })
            
            logger.info(f"Enrollment confirmation email sent to {to_email}")
            
            return {
                "success": True,
                "message_id": response.get("id"),
                "status_code": 200
            }
        
        except Exception as e:
            logger.error(f"Failed to send enrollment confirmation email: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def send_payment_reminder(self, to_email: str, student_name: str, course_name: str, payment_link: str) -> dict:
        """Send payment reminder email"""
        try:
            html_content = f"""
            <html>
                <body style="font-family: Arial, sans-serif;">
                    <div style="max-width: 600px; margin: 0 auto;">
                        <h2 style="color: #667eea;">Complete Your Enrollment</h2>
                        <p>Hi {student_name},</p>
                        <p>Your application for <strong>{course_name}</strong> has been approved!</p>
                        <p>To complete your enrollment, please make the payment using the button below:</p>
                        <div style="text-align: center; margin: 30px 0;">
                            <a href="{payment_link}" style="background: #667eea; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
                                Pay Now
                            </a>
                        </div>
                        <p style="color: #666; font-size: 13px;">
                            Payment link expires in 24 hours. If the button doesn't work, copy and paste this link:<br>
                            {payment_link}
                        </p>
                        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                        <p style="color: #666; font-size: 12px;">
                            EdTech Enrollment System<br>
                            This is an automated message. Please do not reply.
                        </p>
                    </div>
                </body>
            </html>
            """
            
            response = resend.Emails.send({
                "from": self.from_email,
                "to": to_email,
                "subject": f"Complete Your Enrollment - Payment Required",
                "html": html_content,
            })
            
            logger.info(f"Payment reminder email sent to {to_email}")
            
            return {
                "success": True,
                "message_id": response.get("id"),
                "status_code": 200
            }
        
        except Exception as e:
            logger.error(f"Failed to send payment reminder email: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }