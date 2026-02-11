"""
Configuration management for Shadow Guardian
"""
import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Shadow Guardian"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Database
    DATABASE_URL: str = "sqlite:///./shadow_guardian.db"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Email
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    FROM_EMAIL: Optional[str] = None
    
    # Twilio
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""
    
    # AWS
    AWS_REGION: str = "us-east-1"
    SNS_TOPIC_ARN: str = ""
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    
    # Alerts
    ALERT_EMAILS: str = ""
    ALERT_PHONE: str = ""
    
    # Model
    MODEL_PATH: str = "models/autoencoder.pt"
    ANOMALY_THRESHOLD: float = 0.05
    
    # Audio Processing
    SAMPLE_RATE: int = 22050
    AUDIO_DURATION: float = 3.0
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
