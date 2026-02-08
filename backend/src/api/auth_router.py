import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict, Any
from ..database import get_session
from ..models.user import User, UserCreate, UserRead, UserLogin
from ..services.auth_service import create_user, authenticate_user, create_access_token_for_user, create_auth_tokens_for_user
from ..utils.jwt_utils import verify_refresh_token
from ..middleware.auth_middleware import JWTBearer
from pydantic import EmailStr
import re

# Set up logger
logger = logging.getLogger(__name__)


def validate_email_format(email: str) -> bool:
    """Validate email format using regex."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password_strength(password: str) -> list:
    """Validate password strength and return list of validation errors."""
    errors = []

    if len(password) < 8:
        errors.append("Password must be at least 8 characters long")

    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter")

    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter")

    if not re.search(r"\d", password):
        errors.append("Password must contain at least one digit")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        errors.append("Password must contain at least one special character")

    return errors


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=Dict[str, Any])
def register_user(user_create: UserCreate, session: Session = Depends(get_session)):
    """
    Register a new user and return user data with access token.

    Args:
        user_create: User creation data including email, username, and password
        session: Database session dependency

    Returns:
        Dictionary containing user data, access token, and expiration time
    """
    try:
        logger.info(f"Registration attempt for email: {user_create.email}")

        # Validate input data
        if not validate_email_format(user_create.email):
            logger.warning(f"Registration failed: Invalid email format - {user_create.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid email format"
            )

        password_errors = validate_password_strength(user_create.password)
        if password_errors:
            logger.warning(f"Registration failed: Weak password for email - {user_create.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password validation failed: " + "; ".join(password_errors)
            )

        # Validate username length
        if len(user_create.username) < 3 or len(user_create.username) > 30:
            logger.warning(f"Registration failed: Invalid username length for {user_create.username}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username must be between 3 and 30 characters"
            )

        # Create the user in the database
        db_user = create_user(session, user_create)

        # Create access and refresh tokens for the new user
        tokens = create_auth_tokens_for_user(db_user)
        access_token = tokens["access_token"]

        # Convert user to UserRead format
        user_read = UserRead(
            id=db_user.id,
            email=db_user.email,
            username=db_user.username,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )

        logger.info(f"Registration successful for user ID: {db_user.id}")

        # Return user data with tokens
        return {
            "user": user_read,
            "token": access_token,
            "refresh_token": tokens["refresh_token"],
            "token_type": tokens["token_type"],
            "expires_at": "24 hours"  # In a real implementation, we'd calculate the actual expiry
        }
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except ValueError as e:
        logger.warning(f"Registration failed: {str(e)} for email: {user_create.email}")
        # Handle user already exists error
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Unexpected error during registration for email {user_create.email}: {str(e)}")
        # Handle any other errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )


@router.post("/signin", response_model=Dict[str, Any])
def login_user(
    user_login: UserLogin,
    session: Session = Depends(get_session)
):
    """
    Authenticate a user and return user data with access token.

    Args:
        user_login: User login data containing email and password
        session: Database session dependency

    Returns:
        Dictionary containing user data and access token
    """
    email = user_login.email
    password = user_login.password

    logger.info(f"Sign-in attempt for email: {email}")

    # Validate input data
    if not validate_email_format(email):
        logger.warning(f"Sign-in failed: Invalid email format - {email}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    if len(password) == 0:
        logger.warning(f"Sign-in failed: Empty password for email - {email}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password cannot be empty"
        )

    user = authenticate_user(session, email, password)

    if not user:
        logger.warning(f"Failed sign-in attempt for email: {email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create access and refresh tokens for the authenticated user
    tokens = create_auth_tokens_for_user(user)
    access_token = tokens["access_token"]

    # Convert user to UserRead format
    user_read = UserRead(
        id=user.id,
        email=user.email,
        username=user.username,
        created_at=user.created_at,
        updated_at=user.updated_at
    )

    logger.info(f"Successful sign-in for user ID: {user.id}, email: {email}")

    # Return user data with tokens
    return {
        "user": user_read,
        "token": access_token,
        "refresh_token": tokens["refresh_token"],
        "token_type": tokens["token_type"],
        "expires_at": "24 hours"  # In a real implementation, we'd calculate the actual expiry
    }


@router.post("/signout")
def logout_user():
    """
    Logout the current user.

    Returns:
        Success message
    """
    # Since we're using stateless JWT tokens, the server doesn't store session state
    # The client is responsible for removing the token from local storage/cookies
    return {"message": "Signed out successfully"}


@router.post("/refresh", response_model=Dict[str, Any])
def refresh_token(
    refresh_token: str,
    session: Session = Depends(get_session)
):
    """
    Refresh an access token using a refresh token.

    Args:
        refresh_token: Refresh token to use for generating new access token
        session: Database session dependency

    Returns:
        Dictionary containing new access token
    """
    logger.info("Token refresh attempt")

    # Verify the refresh token
    payload = verify_refresh_token(refresh_token)
    if not payload:
        logger.warning("Token refresh failed: Invalid or expired refresh token")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    # Get user ID from payload
    user_id = payload.get("sub")
    if not user_id:
        logger.warning("Token refresh failed: Missing user ID in refresh token")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    # Verify that user still exists
    user = session.get(User, user_id)
    if not user:
        logger.warning(f"Token refresh failed: User with ID {user_id} not found")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    # Create new access token for the user
    user_data = {
        "sub": str(user.id),
        "email": user.email,
        "username": user.username,
    }

    new_access_token = create_access_token_for_user(user)

    logger.info(f"Token refresh successful for user ID: {user.id}")

    return {
        "user": UserRead(
            id=user.id,
            email=user.email,
            username=user.username,
            created_at=user.created_at,
            updated_at=user.updated_at
        ),
        "token": new_access_token,
        "expires_at": "24 hours"
    }