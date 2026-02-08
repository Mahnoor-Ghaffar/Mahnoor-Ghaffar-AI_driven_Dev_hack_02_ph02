from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from datetime import timedelta
from typing import Dict, Any

from ..database import get_session
from ..models.user import UserCreate, UserRead
from ..services.auth import create_user, authenticate_user, create_access_token
from ..middleware.jwt_auth_middleware import JWTBearer

router = APIRouter()


@router.post("/auth/signup", response_model=Dict[str, Any], status_code=status.HTTP_201_CREATED)
def signup(user_create: UserCreate, session: Session = Depends(get_session)):
    """Register a new user account."""
    try:
        # Create the user
        db_user = create_user(session, user_create)

        # Create access token
        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": str(db_user.id)}, expires_delta=access_token_expires
        )

        return {
            "success": True,
            "user": {
                "id": str(db_user.id),
                "email": db_user.email,
                "username": db_user.username
            },
            "token": access_token
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during user registration"
        )


@router.post("/auth/login", response_model=Dict[str, Any])
def login(email: str, password: str, session: Session = Depends(get_session)):
    """Authenticate user and return JWT token."""
    user = authenticate_user(session, email, password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return {
        "success": True,
        "user": {
            "id": str(user.id),
            "email": user.email,
            "username": user.username
        },
        "token": access_token
    }