#!/usr/bin/env python3
"""
Script to run the backend server with error handling for dependency issues
"""

import os
import sys
import subprocess
from pathlib import Path

def install_dependencies():
    """Try to install the required dependencies for Python 3.14"""
    print("Attempting to install backend dependencies for Python 3.14...")

    req_file = Path("requirements_py314.txt")
    if not req_file.exists():
        print(f"Requirements file {req_file} not found!")
        return False

    try:
        # Try to install dependencies
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", str(req_file)
        ], check=True, capture_output=True, text=True)

        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install dependencies: {e}")
        print(f"Error output: {e.stderr}")
        return False

def create_minimal_backend():
    """Create a minimal backend that doesn't rely on problematic dependencies"""
    print("Creating minimal backend server...")

    minimal_app_content = '''
from fastapi import FastAPI
import uvicorn
import os

# Create a simple app that doesn't require complex dependencies
app = FastAPI(title="Todo API - Minimal Version", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Todo API is running", "status": "minimal_backend"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "todo-api-minimal", "version": "1.0.0"}

# Placeholder endpoints
@app.get("/api/placeholder")
def placeholder():
    return {"status": "placeholder", "message": "Backend dependencies need proper setup"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''

    with open("minimal_backend.py", "w") as f:
        f.write(minimal_app_content)

    print("Minimal backend created as minimal_backend.py")
    return True

def run_minimal_backend():
    """Run the minimal backend server"""
    try:
        import uvicorn
        import fastapi

        # Import the main app if possible, otherwise use minimal
        try:
            from src.main import app
            print("Using original backend structure...")
        except ImportError as e:
            print(f"Could not import original backend: {e}")
            print("Creating and using minimal backend...")

            if not os.path.exists("minimal_backend.py"):
                create_minimal_backend()

            from minimal_backend import app

        print("Starting backend server on http://localhost:8000")
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

    except ImportError as e:
        print(f"Required packages not available: {e}")
        print("Creating and running minimal backend...")

        if not os.path.exists("minimal_backend.py"):
            create_minimal_backend()

        import importlib.util
        spec = importlib.util.spec_from_file_location("minimal_backend", "minimal_backend.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        import uvicorn
        uvicorn.run(module.app, host="0.0.0.0", port=8000)

def main():
    print(f"Running with Python {sys.version}")

    # Set working directory to backend
    os.chdir(Path(__file__).parent)

    # Try to install dependencies first
    if install_dependencies():
        print("Dependencies installed, attempting to run backend...")
        run_minimal_backend()
    else:
        print("Dependency installation failed, running minimal backend...")
        run_minimal_backend()

if __name__ == "__main__":
    main()