from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import sys
import logging

# Add the src directory to the path so we can import modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Configure logging
logging.basicConfig(level=logging.INFO)

# Create FastAPI app
app = FastAPI(
    title="Todo API - Full Functionality",
    version="1.0.0",
    description="Secure Todo API with JWT authentication and user isolation - Full Implementation"
)

# Add CORS middleware configuration for secure communication with frontend
allowed_origins_str = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:3001")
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

# Try to import and include the actual routers
try:
    from src.api.auth_router import router as auth_router
    from src.api.task_router import router as task_router

    # Include routers with the proper prefix
    app.include_router(auth_router, prefix="/api", tags=["auth"])
    app.include_router(task_router, prefix="/api", tags=["tasks"])

    print("Successfully imported and included auth and task routers")
except ImportError as e:
    print(f"Error importing routers: {e}")
    print("Falling back to placeholder routes...")

    from fastapi import HTTPException, status
    from pydantic import BaseModel
    from typing import Dict, Any

    # Define minimal models for the placeholder routes
    class UserCreate(BaseModel):
        email: str
        username: str
        password: str

    @app.post("/api/auth/signup", response_model=Dict[str, Any])
    def register_user(user_create: UserCreate):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Backend dependencies not properly configured. Authentication service unavailable."
        )

    @app.post("/api/auth/signin", response_model=Dict[str, Any])
    def login_user(email: str, password: str):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Backend dependencies not properly configured. Authentication service unavailable."
        )

@app.get("/")
def read_root():
    return {"message": "Todo API is running", "status": "full_functionality", "dependencies": "partial"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "todo-api-full", "version": "1.0.0"}

if __name__ == "__main__":
    print("Starting full functionality backend server on http://localhost:8000")
    print("Attempting to load authentication and task routes...")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)