"""
Minimal backend for testing signup functionality
This avoids the SQLModel/SQLAlchemy dependencies that require compilation
"""

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
import re
import uuid
from datetime import datetime, timedelta
import jwt
import hashlib
import secrets
from fastapi.middleware.cors import CORSMiddleware

# Initialize FastAPI app
app = FastAPI(
    title="Minimal Todo API",
    version="1.0.0",
    description="Minimal API for testing signup functionality"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Frontend origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# No password hashing context needed with our custom implementation

# Secret key for JWT (in production, use environment variable)
SECRET_KEY = "your-secret-key-change-this-in-production"
ALGORITHM = "HS256"

# Mock user storage (in memory)
users_db = {}

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    user: dict
    token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_at: str = "24 hours"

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

def validate_username_length(username: str) -> list:
    """Validate username length and return list of validation errors."""
    errors = []

    if len(username) < 3 or len(username) > 30:
        errors.append("Username must be between 3 and 30 characters")

    return errors

def hash_password(password: str) -> str:
    """Hash a password using SHA-256 with a random salt."""
    salt = secrets.token_hex(32)  # Generate a 64-character hex salt
    salted_password = password + salt
    hashed = hashlib.sha256(salted_password.encode()).hexdigest()
    return f"{hashed}:{salt}"

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password."""
    if ':' not in hashed_password:
        return False

    stored_hash, salt = hashed_password.split(':', 1)
    salted_password = plain_password + salt
    computed_hash = hashlib.sha256(salted_password.encode()).hexdigest()

    return computed_hash == stored_hash

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=30)

    to_encode.update({"exp": expire.timestamp()})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

@app.post("/api/auth/signup", response_model=TokenResponse)
def signup(user_create: UserCreate):
    """Register a new user and return JWT token."""
    # Validate input data
    if not validate_email_format(user_create.email):
        raise HTTPException(status_code=400, detail="Invalid email format")

    password_errors = validate_password_strength(user_create.password)
    if password_errors:
        raise HTTPException(status_code=400, detail="Password validation failed: " + "; ".join(password_errors))

    username_errors = validate_username_length(user_create.username)
    if username_errors:
        raise HTTPException(status_code=400, detail="Username validation failed: " + "; ".join(username_errors))

    # Check if user already exists
    if user_create.email in users_db:
        raise HTTPException(status_code=409, detail="Email already registered")

    if any(user['username'] == user_create.username for user in users_db.values()):
        raise HTTPException(status_code=409, detail="Username already taken")

    # Create user
    user_id = str(uuid.uuid4())
    hashed_password = hash_password(user_create.password)

    user_data = {
        "id": user_id,
        "email": user_create.email,
        "username": user_create.username,
        "password_hash": hashed_password,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }

    users_db[user_create.email] = user_data

    # Create access token
    token_data = {
        "sub": user_id,
        "email": user_create.email,
        "username": user_create.username
    }

    access_token = create_access_token(
        data=token_data,
        expires_delta=timedelta(hours=24)
    )

    return {
        "user": {
            "id": user_id,
            "email": user_create.email,
            "username": user_create.username,
            "created_at": user_data["created_at"],
            "updated_at": user_data["updated_at"]
        },
        "token": access_token,
        "refresh_token": None,
        "token_type": "bearer",
        "expires_at": "24 hours"
    }

@app.post("/api/auth/signin", response_model=TokenResponse)
def login(user_login: UserLogin):
    """Authenticate a user and return JWT token."""
    # Validate input
    if not validate_email_format(user_login.email):
        raise HTTPException(status_code=400, detail="Invalid email format")

    # Check if user exists
    if user_login.email not in users_db:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    user = users_db[user_login.email]

    # Verify password
    if not verify_password(user_login.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    # Create access token
    token_data = {
        "sub": user["id"],
        "email": user["email"],
        "username": user["username"]
    }

    access_token = create_access_token(
        data=token_data,
        expires_delta=timedelta(hours=24)
    )

    return {
        "user": {
            "id": user["id"],
            "email": user["email"],
            "username": user["username"],
            "created_at": user["created_at"],
            "updated_at": user["updated_at"]
        },
        "token": access_token,
        "refresh_token": None,
        "token_type": "bearer",
        "expires_at": "24 hours"
    }

@app.get("/")
def read_root():
    return {"message": "Welcome to the Minimal Todo API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "minimal-todo-api", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)