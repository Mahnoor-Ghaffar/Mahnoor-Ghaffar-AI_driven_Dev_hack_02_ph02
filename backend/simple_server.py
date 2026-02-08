#!/usr/bin/env python3
"""
Simple script to run the backend with minimal dependencies
"""

import sys
import os
import threading
import time

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def run_backend():
    try:
        from fastapi import FastAPI
        from uvicorn import run
        import os

        # Set environment for SQLite database
        os.environ.setdefault('DATABASE_URL', 'sqlite:///./todo_app.db')

        # Import the main app
        from src.main import app

        print("Starting backend server...")
        print("Backend will be available at http://localhost:8000")

        # Run the server
        run(app, host="0.0.0.0", port=8000, reload=False)

    except ImportError as e:
        print(f"Import error: {e}")
        print("Some dependencies may be missing.")
        print("Trying alternative approach...")

        # Create a simple placeholder server
        from fastapi import FastAPI
        import uvicorn

        app = FastAPI()

        @app.get("/")
        def read_root():
            return {"message": "Backend placeholder - dependencies need to be installed properly"}

        print("Starting placeholder backend server...")
        print("Backend will be available at http://localhost:8000")

        uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    run_backend()