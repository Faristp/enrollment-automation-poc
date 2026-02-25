from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./enrollment.db"
    
    # HubSpot
    HUBSPOT_API_KEY: str = ""

    RESEND_API_KEY: str = ""
    # SendGrid
    SENDGRID_API_KEY: str = ""
    FROM_EMAIL: str = "faris.muhammed@pumexinfotech.com"
    
    # Stripe
    STRIPE_API_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""
    
    # App
    FRONTEND_URL: str = "http://localhost:3000"
    ENVIRONMENT: str = "development"
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()