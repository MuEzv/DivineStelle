from pydantic import BaseModel, EmailStr, DateTimeFormatError
from typing import Optional, List
from datetime import datetime
from enum import Enum


class DivinationType(str, Enum):
    """Types of divination methods."""
    CRYSTAL = "crystal"
    PLANCHETTE = "planchette"
    TAROT = "tarot"


class PaymentStatus(str, Enum):
    """Payment status."""
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


# User schemas
class UserBase(BaseModel):
    email: EmailStr
    username: Optional[str] = None
    zodiac_sign: Optional[str] = None
    birth_date: Optional[datetime] = None


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[int] = None


# Draw schemas
class DrawCreate(BaseModel):
    divination_type: DivinationType
    question: Optional[str] = None  # Optional user question for the reading


class DrawResult(BaseModel):
    """Structure for divination result data."""
    cards: Optional[List[dict]] = None  # For tarot
    symbols: Optional[List[str]] = None  # For crystal
    message: Optional[str] = None  # For planchette
    overall_meaning: str
    keywords: List[str]


class DrawResponse(BaseModel):
    id: int
    user_id: int
    divination_type: DivinationType
    result: dict  # Parsed JSON result
    interpretation: str
    is_free: bool
    created_at: datetime
    hints_available: List[str] = []  # Available hint types
    
    class Config:
        from_attributes = True


class DailyDrawStatus(BaseModel):
    """Status of daily free draw."""
    has_used_free_draw: bool
    free_draws_remaining: int
    next_reset_time: datetime
    total_draws_available: int  # Including purchased draws


# Purchase schemas
class ProductInfo(BaseModel):
    """Product information for in-app purchases."""
    product_id: str
    name: str
    description: str
    price: float
    currency: str
    draws_granted: int
    platform_product_id: str  # RevenueCat/Stripe product ID


class PurchaseCreate(BaseModel):
    product_id: str
    transaction_id: str
    receipt_data: Optional[str] = None  # For mobile app store receipts


class PurchaseResponse(BaseModel):
    id: int
    product_name: str
    amount: float
    currency: str
    draws_granted: int
    status: PaymentStatus
    created_at: datetime
    
    class Config:
        from_attributes = True


# Hint schemas
class HintUnlock(BaseModel):
    draw_id: int
    hint_type: str  # e.g., "love", "career", "health"


class HintResponse(BaseModel):
    id: int
    draw_id: int
    hint_type: str
    content: str
    is_unlocked: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
