import jwt
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from fastapi import HTTPException
from ..models.user import UserRead

# Load JWT secret from environment
JWT_SECRET = os.getenv("BETTER_AUTH_SECRET", "your-super-secret-jwt-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1440  # 24 hours


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a new access token with the given data.

    Args:
        data: Dictionary containing the data to encode in the token
        expires_delta: Optional timedelta for token expiration (defaults to 24 hours)

    Returns:
        Encoded JWT token as string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire, "iat": datetime.utcnow()})

    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify and decode a JWT token.

    Args:
        token: JWT token string to verify

    Returns:
        Decoded token payload if valid, None if invalid
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])

        # Check if token is expired
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.utcnow():
            return None

        return payload
    except jwt.PyJWTError:
        return None


def decode_token_payload(token: str) -> Optional[Dict[str, Any]]:
    """
    Decode JWT token without verifying expiration.

    Args:
        token: JWT token string to decode

    Returns:
        Decoded token payload if valid signature, None if invalid signature
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM], options={"verify_exp": False})
        return payload
    except jwt.PyJWTError:
        return None


def is_token_expired(token: str) -> bool:
    """
    Check if a JWT token is expired.

    Args:
        token: JWT token string to check

    Returns:
        True if token is expired, False otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return True

    exp = payload.get("exp")
    if not exp:
        return True  # No expiration claim means expired

    return datetime.fromtimestamp(exp) < datetime.utcnow()


def extract_user_data_from_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Extract user data from a JWT token.

    Args:
        token: JWT token string to extract user data from

    Returns:
        Dictionary with user data if token is valid, None otherwise
    """
    payload = verify_token(token)
    if not payload:
        return None

    # Extract user-related fields from the token
    user_data = {
        "user_id": payload.get("sub"),
        "email": payload.get("email"),
        "username": payload.get("username"),
        "is_authenticated": True,
        "token_expiry": datetime.fromtimestamp(payload.get("exp", 0))
    }

    return user_data


def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a refresh token with extended expiration time.

    Args:
        data: Dictionary containing the data to encode in the token
        expires_delta: Optional timedelta for token expiration (defaults to 7 days)

    Returns:
        Encoded JWT refresh token as string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=7)  # 7 days for refresh token

    to_encode.update({"exp": expire, "iat": datetime.utcnow(), "type": "refresh"})

    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
    return encoded_jwt


def create_tokens_pair(user_data: dict):
    """
    Create both access and refresh tokens for a user.

    Args:
        user_data: User data to include in the tokens

    Returns:
        Dictionary containing both access and refresh tokens
    """
    # Create access token (24 hours)
    access_token = create_access_token(
        data=user_data,
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    # Create refresh token (7 days)
    refresh_token = create_refresh_token(data=user_data)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


def verify_refresh_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify a refresh token specifically.

    Args:
        token: Refresh token string to verify

    Returns:
        Decoded token payload if valid, None if invalid
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])

        # Check if token is expired
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.utcnow():
            return None

        # Check if this is actually a refresh token
        token_type = payload.get("type")
        if token_type != "refresh":
            return None

        return payload
    except jwt.PyJWTError:
        return None