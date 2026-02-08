"""
Simple test server to test signup functionality
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import re

# Initialize FastAPI app
app = FastAPI(title="Test API")

class UserCreate(BaseModel):
    email: str
    username: str
    password: str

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

@app.post("/api/auth/signup")
def signup(user_create: UserCreate):
    # Validate password strength
    password_errors = validate_password_strength(user_create.password)
    if password_errors:
        return {"error": "Password validation failed: " + "; ".join(password_errors)}

    # Check username length
    if len(user_create.username) < 3 or len(user_create.username) > 30:
        return {"error": "Username must be between 3 and 30 characters"}

    # If all validations pass, return success
    return {
        "success": True,
        "user": {
            "id": "test-user-id",
            "email": user_create.email,
            "username": user_create.username
        },
        "token": "test-token"
    }

@app.get("/")
def read_root():
    return {"message": "Test API running", "status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)