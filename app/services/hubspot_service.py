import requests
from app.config import settings
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class HubSpotService:
    def __init__(self):
        self.api_key = settings.HUBSPOT_API_KEY
        self.base_url = "https://api.hubapi.com"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def create_or_update_contact(self, email: str, first_name: str, last_name: str, phone: str = None) -> Optional[Dict[str, Any]]:
        """Create or update contact in HubSpot"""
        try:
            url = f"{self.base_url}/crm/v3/objects/contacts"
            
            properties = {
                "firstname": first_name,
                "lastname": last_name,
                "email": email,
            }
            
            if phone:
                properties["phone"] = phone
            
            data = {
                "properties": properties
            }
            
            response = requests.post(url, json=data, headers=self.headers)
            
            if response.status_code in [200, 201]:
                contact_data = response.json()
                contact_id = contact_data.get("id")
                logger.info(f"HubSpot contact created/updated: {contact_id} for {email}")
                return {
                    "success": True,
                    "contact_id": contact_id,
                    "email": email
                }
            else:
                logger.error(f"HubSpot API error: {response.status_code} - {response.text}")
                return {
                    "success": False,
                    "error": response.text
                }
        
        except Exception as e:
            logger.error(f"Error creating HubSpot contact: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def create_deal(self, contact_id: str, deal_name: str, course_name: str, amount: float = 0) -> Optional[Dict[str, Any]]:
        """Create deal in HubSpot"""
        try:
            url = f"{self.base_url}/crm/v3/objects/deals"
            
            data = {
                "properties": {
                    "dealname": deal_name,
                    "dealstage": "applicationsubmitted",
                    "amount": str(amount),
                    "pipeline": "default"
                }
            }
            
            response = requests.post(url, json=data, headers=self.headers)
            
            if response.status_code in [200, 201]:
                deal_data = response.json()
                deal_id = deal_data.get("id")
                
                # Associate contact to deal
                self.associate_contact_to_deal(contact_id, deal_id)
                
                logger.info(f"HubSpot deal created: {deal_id}")
                return {
                    "success": True,
                    "deal_id": deal_id
                }
            else:
                logger.error(f"HubSpot deal creation error: {response.status_code} - {response.text}")
                return {
                    "success": False,
                    "error": response.text
                }
        
        except Exception as e:
            logger.error(f"Error creating HubSpot deal: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }

    def associate_contact_to_deal(self, contact_id: str, deal_id: str) -> bool:
        """Associate contact to deal"""
        try:
            url = f"{self.base_url}/crm/v3/objects/deals/{deal_id}/associations/contacts/{contact_id}"
            
            data = {
                "association_category": "HUBSPOT_DEFINED",
                "association_type_id": 3
            }
            
            response = requests.put(url, json=data, headers=self.headers)
            
            if response.status_code in [200, 201, 204]:
                logger.info(f"Contact {contact_id} associated to deal {deal_id}")
                return True
            else:
                logger.error(f"Association error: {response.status_code} - {response.text}")
                return False
        
        except Exception as e:
            logger.error(f"Error associating contact to deal: {str(e)}")
            return False

    def update_deal_stage(self, deal_id: str, stage: str) -> bool:
        """Update deal stage"""
        try:
            url = f"{self.base_url}/crm/v3/objects/deals/{deal_id}"
            
            data = {
                "properties": {
                    "dealstage": stage
                }
            }
            
            response = requests.patch(url, json=data, headers=self.headers)
            
            if response.status_code in [200, 201]:
                logger.info(f"Deal {deal_id} stage updated to {stage}")
                return True
            else:
                logger.error(f"Deal update error: {response.status_code} - {response.text}")
                return False
        
        except Exception as e:
            logger.error(f"Error updating deal stage: {str(e)}")
            return False