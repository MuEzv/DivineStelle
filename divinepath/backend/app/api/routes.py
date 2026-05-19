from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app.models.database import get_db, User, Draw, Purchase, Hint, DivinationType
from app.schemas.schemas import (
    UserCreate, UserLogin, UserResponse, Token,
    DrawCreate, DrawResponse, DailyDrawStatus,
    ProductInfo, PurchaseCreate, PurchaseResponse,
    HintUnlock, HintResponse
)
from app.core.security import get_password_hash, verify_password
from app.core.jwt import create_access_token, decode_access_token
from app.core.config import settings
from app.services.divination_service import DivinationService

router = APIRouter()


# Helper functions
def get_current_user(token: str, db: Session):
    """Get current user from JWT token."""
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    
    email = payload.get("sub")
    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    
    return user


def check_daily_draw_limit(user: User, db: Session) -> tuple[bool, int]:
    """Check if user has used their free draw today."""
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1)
    
    free_draws_today = db.query(Draw).filter(
        Draw.user_id == user.id,
        Draw.is_free == True,
        Draw.created_at >= today_start,
        Draw.created_at < today_end
    ).count()
    
    has_used = free_draws_today >= settings.FREE_DRAWS_PER_DAY
    
    # Count total purchased draws remaining
    total_purchased = db.query(Purchase).filter(
        Purchase.user_id == user.id,
        Purchase.status == "completed"
    ).all()
    
    total_used_paid = db.query(Draw).filter(
        Draw.user_id == user.id,
        Draw.is_free == False
    ).count()
    
    total_granted = sum(p.draws_granted for p in total_purchased)
    remaining_paid = max(0, total_granted - total_used_paid)
    
    return has_used, remaining_paid


# Auth endpoints
@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    # Check if user exists
    existing_user = db.query(User).filter(
        (User.email == user_data.email) | (User.username == user_data.username)
    ).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or username already registered"
        )
    
    # Create new user
    db_user = User(
        email=user_data.email,
        hashed_password=get_password_hash(user_data.password),
        username=user_data.username,
        zodiac_sign=user_data.zodiac_sign,
        birth_date=user_data.birth_date
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """Login and get access token."""
    user = db.query(User).filter(User.email == user_data.email).first()
    
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )
    
    access_token = create_access_token(data={"sub": user.email, "user_id": user.id})
    
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserResponse)
def get_current_user_info(
    db: Session = Depends(get_db),
    token: str = None
):
    """Get current user information."""
    # Simplified for demo - in production, extract from header
    if token:
        user = get_current_user(token, db)
        return user
    
    # For demo purposes, return first user
    user = db.query(User).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No users found"
        )
    return user


# Draw endpoints
@router.get("/draws/daily-status", response_model=DailyDrawStatus)
def get_daily_draw_status(
    db: Session = Depends(get_db),
    token: str = None
):
    """Get daily draw status for current user."""
    # Simplified for demo
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    has_used, remaining_paid = check_daily_draw_limit(user, db)
    
    next_reset = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
    
    return DailyDrawStatus(
        has_used_free_draw=has_used,
        free_draws_remaining=0 if has_used else 1,
        next_reset_time=next_reset,
        total_draws_available=(0 if has_used else 1) + remaining_paid
    )


@router.post("/draws", response_model=DrawResponse)
def perform_draw(
    draw_data: DrawCreate,
    db: Session = Depends(get_db),
    token: str = None
):
    """Perform a divination reading with optional RAG enhancement."""
    # Simplified user retrieval for demo
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if user can draw
    has_used_free, remaining_paid = check_daily_draw_limit(user, db)
    
    # Determine if this is a free draw
    is_free = False
    if not has_used_free:
        is_free = True
    elif remaining_paid > 0:
        is_free = False
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Daily free draw limit reached. Please purchase more draws."
        )
    
    # Prepare user context for RAG enhancement
    user_context = {
        "name": user.username,
        "zodiac": user.zodiac_sign,
        "focus_area": draw_data.context or "general",
        "question": draw_data.question or "What guidance do you have for me today?"
    }
    
    # Perform the reading with RAG enhancement
    reading_result = DivinationService.perform_reading(
        draw_data.divination_type, 
        draw_data.question,
        user_context=user_context
    )
    
    # Create draw record
    db_draw = Draw(
        user_id=user.id,
        divination_type=draw_data.divination_type,
        result=str(reading_result),  # Store as JSON string
        interpretation=reading_result.get("rag_enhanced_interpretation") or reading_result["full_interpretation"],
        is_free=is_free
    )
    
    db.add(db_draw)
    db.commit()
    db.refresh(db_draw)
    
    # Get available hint types
    hint_types = DivinationService.get_hint_types()
    
    return DrawResponse(
        id=db_draw.id,
        user_id=db_draw.user_id,
        divination_type=db_draw.divination_type,
        result=reading_result,
        interpretation=db_draw.interpretation,
        is_free=db_draw.is_free,
        created_at=db_draw.created_at,
        hints_available=hint_types
    )


@router.get("/draws", response_model=List[DrawResponse])
def get_user_draws(
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
    token: str = None
):
    """Get user's draw history."""
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    draws = db.query(Draw).filter(
        Draw.user_id == user.id
    ).order_by(Draw.created_at.desc()).offset(offset).limit(limit).all()
    
    return [
        DrawResponse(
            id=draw.id,
            user_id=draw.user_id,
            divination_type=draw.divination_type,
            result={},  # Would need to parse JSON in production
            interpretation=draw.interpretation,
            is_free=draw.is_free,
            created_at=draw.created_at,
            hints_available=[]
        )
        for draw in draws
    ]


# Products endpoint
@router.get("/products", response_model=List[ProductInfo])
def get_products():
    """Get available in-app purchase products."""
    products = [
        ProductInfo(
            product_id="draws_5",
            name="5 Extra Draws",
            description="Get 5 additional divination draws",
            price=0.99,
            currency="USD",
            draws_granted=5,
            platform_product_id="com.divinepath.draws.5"
        ),
        ProductInfo(
            product_id="draws_20",
            name="20 Extra Draws",
            description="Get 20 additional divination draws",
            price=2.99,
            currency="USD",
            draws_granted=20,
            platform_product_id="com.divinepath.draws.20"
        ),
        ProductInfo(
            product_id="draws_50",
            name="50 Extra Draws",
            description="Get 50 additional divination draws",
            price=5.99,
            currency="USD",
            draws_granted=50,
            platform_product_id="com.divinepath.draws.50"
        ),
        ProductInfo(
            product_id="premium_monthly",
            name="Premium Monthly",
            description="Unlimited draws for 30 days",
            price=9.99,
            currency="USD",
            draws_granted=999,
            platform_product_id="com.divinepath.premium.monthly"
        ),
        ProductInfo(
            product_id="lifetime",
            name="Lifetime Access",
            description="Unlimited draws forever",
            price=59.99,
            currency="USD",
            draws_granted=9999,
            platform_product_id="com.divinepath.lifetime"
        ),
    ]
    
    return products


# Hints endpoints
@router.post("/hints/unlock", response_model=HintResponse)
def unlock_hint(
    hint_data: HintUnlock,
    db: Session = Depends(get_db),
    token: str = None
):
    """Unlock a hint for a specific draw."""
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Verify draw belongs to user
    draw = db.query(Draw).filter(
        Draw.id == hint_data.draw_id,
        Draw.user_id == user.id
    ).first()
    
    if not draw:
        raise HTTPException(status_code=404, detail="Draw not found")
    
    # Check if hint already exists
    existing_hint = db.query(Hint).filter(
        Hint.draw_id == hint_data.draw_id,
        Hint.hint_type == hint_data.hint_type
    ).first()
    
    if existing_hint:
        existing_hint.is_unlocked = True
        db.commit()
        db.refresh(existing_hint)
        return existing_hint
    
    # Generate new hint
    reading_result = {}  # In production, parse from draw.result
    hint_content = DivinationService.generate_hint(reading_result, hint_data.hint_type)
    
    db_hint = Hint(
        user_id=user.id,
        draw_id=hint_data.draw_id,
        hint_type=hint_data.hint_type,
        content=hint_content,
        is_unlocked=True
    )
    
    db.add(db_hint)
    db.commit()
    db.refresh(db_hint)
    
    return db_hint


@router.get("/draws/{draw_id}/hints", response_model=List[HintResponse])
def get_draw_hints(
    draw_id: int,
    db: Session = Depends(get_db),
    token: str = None
):
    """Get all hints for a specific draw."""
    user = db.query(User).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    hints = db.query(Hint).filter(
        Hint.draw_id == draw_id,
        Hint.user_id == user.id
    ).all()
    
    return hints
