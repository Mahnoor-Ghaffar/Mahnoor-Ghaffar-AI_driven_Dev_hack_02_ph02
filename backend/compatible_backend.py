from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os

# Create app with minimal problematic code
app = FastAPI(
    title="Todo API - Compatible Version",
    version="1.0.0",
    description="Todo API compatible with Python 3.14"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, change this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Todo API is running", "status": "running", "python_version": "3.14-compatible"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "todo-api", "version": "1.0.0"}

# Placeholder endpoints
@app.get("/api/tasks")
def get_tasks():
    return {"tasks": [], "message": "Backend running in compatibility mode"}

@app.post("/api/tasks")
def create_task():
    return {"status": "success", "message": "Task would be created in full version"}

@app.get("/api/auth/me")
def get_current_user():
    return {"user": None, "authenticated": False}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
