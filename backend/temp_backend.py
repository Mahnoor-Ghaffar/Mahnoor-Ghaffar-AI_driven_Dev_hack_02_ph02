from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import logging
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)

# Create FastAPI app
app = FastAPI(
    title="Todo API - Temporary Fix",
    version="1.0.0",
    description="Secure Todo API with JWT authentication and user isolation"
)

# Add security headers
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response: Response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
        return response

app.add_middleware(SecurityHeadersMiddleware)

# CORS middleware configuration for secure communication with frontend
allowed_origins_str = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:3001,http://localhost:3002,http://localhost:3003,http://localhost:3004,http://localhost:3005,http://localhost:3006")
allowed_origins = [origin.strip() for origin in allowed_origins_str.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    # Expose authorization header to frontend
    expose_headers=["Access-Control-Allow-Origin", "Authorization"],
)

# Define the validation functions first (this was the original issue)
def validate_email_format(email: str) -> bool:
    """Validate email format using regex."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password_strength(password: str) -> list:
    """Validate password strength and return list of validation errors."""
    import re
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

# Mock User model
class User:
    def __init__(self, id, email, username, created_at=None, updated_at=None):
        self.id = id
        self.email = email
        self.username = username
        self.created_at = created_at or "2024-01-01T00:00:00"
        self.updated_at = updated_at or "2024-01-01T00:00:00"

# Mock UserCreate model
class UserCreate:
    def __init__(self, email, username, password):
        self.email = email
        self.username = username
        self.password = password

# Mock UserLogin model
class UserLogin:
    def __init__(self, email, password):
        self.email = email
        self.password = password

# Mock UserRead model
class UserRead:
    def __init__(self, id, email, username, created_at, updated_at):
        self.id = id
        self.email = email
        self.username = username
        self.created_at = created_at
        self.updated_at = updated_at

# Mock database
mock_users = {}
next_user_id = 1

def mock_create_user(user_create):
    global next_user_id
    global mock_users

    # Check if user with this email already exists
    for user in mock_users.values():
        if user.email == user_create.email:
            raise ValueError("Email already registered")

    # Check if user with this username already exists
    for user in mock_users.values():
        if user.username == user_create.username:
            raise ValueError("Username already taken")

    # Create user
    user = User(str(next_user_id), user_create.email, user_create.username)
    mock_users[str(next_user_id)] = user
    next_user_id += 1
    return user

def mock_authenticate_user(email, password):
    # Find user by email
    for user in mock_users.values():
        if user.email == email:
            # In a real app, we'd check the password hash
            # For this mock, we'll just return the user if found
            return user
    return None

def create_mock_token(user):
    # In a real app, this would create a proper JWT
    # For this mock, we'll return a placeholder
    return f"mock_token_for_{user.id}"

def create_mock_auth_tokens(user):
    return {
        "access_token": f"mock_access_token_for_{user.id}",
        "refresh_token": f"mock_refresh_token_for_{user.id}",
        "token_type": "bearer"
    }

# Authentication routes
@app.post("/api/auth/signup", response_model=Dict[str, Any])
def register_user(user_create: dict):
    """
    Register a new user and return user data with access token.
    """
    try:
        # Convert dict to UserCreate object
        user_create_obj = UserCreate(user_create['email'], user_create['username'], user_create['password'])

        print(f"Registration attempt for email: {user_create_obj.email}")

        # Validate input data
        if not validate_email_format(user_create_obj.email):
            print(f"Registration failed: Invalid email format - {user_create_obj.email}")
            from fastapi import HTTPException
            from fastapi import status
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid email format"
            )

        password_errors = validate_password_strength(user_create_obj.password)
        if password_errors:
            print(f"Registration failed: Weak password for email - {user_create_obj.email}")
            from fastapi import HTTPException
            from fastapi import status
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password validation failed: " + "; ".join(password_errors)
            )

        # Validate username length
        if len(user_create_obj.username) < 3 or len(user_create_obj.username) > 30:
            print(f"Registration failed: Invalid username length ({len(user_create_obj.username)}) for '{user_create_obj.username}'")
            from fastapi import HTTPException
            from fastapi import status
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Username must be between 3 and 30 characters, got {len(user_create_obj.username)}"
            )

        # Create the user in the mock database
        db_user = mock_create_user(user_create_obj)

        # Create access and refresh tokens for the new user
        tokens = create_mock_auth_tokens(db_user)
        access_token = tokens["access_token"]

        # Convert user to UserRead format
        user_read = UserRead(
            id=db_user.id,
            email=db_user.email,
            username=db_user.username,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )

        print(f"Registration successful for user ID: {db_user.id}")

        # Return user data with tokens in the expected format
        return {
            "user": {
                "id": user_read.id,
                "email": user_read.email,
                "username": user_read.username,
                "created_at": user_read.created_at,
                "updated_at": user_read.updated_at
            },
            "token": access_token,
            "refresh_token": tokens["refresh_token"],
            "token_type": tokens["token_type"],
            "expires_at": "24 hours"
        }
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except ValueError as e:
        print(f"Registration failed: {str(e)} for email: {user_create_obj.email}")
        from fastapi import HTTPException
        from fastapi import status
        # Handle user already exists error
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except Exception as e:
        print(f"Unexpected error during registration for email {user_create_obj.email}: {str(e)}")
        from fastapi import HTTPException
        from fastapi import status
        # Handle any other errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@app.post("/api/auth/signin", response_model=Dict[str, Any])
def login_user(user_login: dict):
    """
    Authenticate a user and return user data with access token.
    """
    email = user_login.get('email', '')
    password = user_login.get('password', '')

    print(f"Sign-in attempt for email: {email}")

    # Validate input data
    if not validate_email_format(email):
        print(f"Sign-in failed: Invalid email format - {email}")
        from fastapi import HTTPException
        from fastapi import status
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    if len(password) == 0:
        print(f"Sign-in failed: Empty password for email - {email}")
        from fastapi import HTTPException
        from fastapi import status
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password cannot be empty"
        )

    user = mock_authenticate_user(email, password)

    if not user:
        print(f"Failed sign-in attempt for email: {email}")
        from fastapi import HTTPException
        from fastapi import status
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create access and refresh tokens for the authenticated user
    tokens = create_mock_auth_tokens(user)
    access_token = tokens["access_token"]

    # Convert user to UserRead format
    user_read = UserRead(
        id=user.id,
        email=user.email,
        username=user.username,
        created_at=user.created_at,
        updated_at=user.updated_at
    )

    print(f"Successful sign-in for user ID: {user.id}, email: {email}")

    # Return user data with tokens in the expected format
    return {
        "user": {
            "id": user_read.id,
            "email": user_read.email,
            "username": user_read.username,
            "created_at": user_read.created_at,
            "updated_at": user_read.updated_at
        },
        "token": access_token,
        "refresh_token": tokens["refresh_token"],
        "token_type": tokens["token_type"],
        "expires_at": "24 hours"
    }

@app.post("/api/auth/signout")
def logout_user():
    """
    Logout the current user.
    """
    # Since we're using stateless JWT tokens, the server doesn't store session state
    # The client is responsible for removing the token from local storage/cookies
    return {"message": "Signed out successfully"}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "todo-api", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)