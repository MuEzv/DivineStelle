from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App settings
    APP_NAME: str = "DivinePath API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "sqlite:///./data/divinepath.db"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Payment
    STRIPE_SECRET_KEY: Optional[str] = None
    REVENUECAT_API_KEY: Optional[str] = None
    
    # Divination settings
    FREE_DRAWS_PER_DAY: int = 1
    NEW_USER_BONUS_DRAWS: int = 3
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
