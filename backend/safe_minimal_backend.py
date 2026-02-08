from fastapi import FastAPI
import uvicorn

# Create a minimal app that doesn't trigger the pydantic errors
app = FastAPI(title="Todo API - Safe Minimal Version", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Todo API is running", "status": "safe_minimal_backend", "python_version": "3.14"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "todo-api-safe-minimal", "version": "1.0.0"}

# Simple placeholder endpoints
@app.get("/api/tasks")
def get_tasks():
    return {"tasks": [], "message": "Backend needs dependency fix for full functionality"}

@app.post("/api/tasks")
def create_task():
    return {"status": "error", "message": "Backend dependencies need to be properly configured"}

@app.get("/api/auth/me")
def get_current_user():
    return {"user": None, "message": "Authentication not available - dependencies need fixing"}

if __name__ == "__main__":
    print("Starting minimal backend server on http://localhost:8000")
    print("This is a safe minimal version due to dependency compatibility issues with Python 3.14")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)