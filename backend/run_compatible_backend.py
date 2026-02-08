#!/usr/bin/env python3
"""
Script to run a minimal backend that works with Python 3.14
"""

import os
import sys
import subprocess
import importlib.util
from pathlib import Path

def create_compatible_backend():
    """Create a backend that avoids the problematic pydantic issues"""

    # Create a minimal FastAPI-compatible server without problematic imports
    minimal_app_content = '''from fastapi import FastAPI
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
'''

    with open("compatible_backend.py", "w") as f:
        f.write(minimal_app_content)

    print("Compatible backend created.")

def run_compatible_backend():
    """Run the compatible backend"""
    try:
        # Try to run with the compatible backend
        spec = importlib.util.spec_from_file_location("compatible_backend", "compatible_backend.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Run the app
        import uvicorn
        uvicorn.run(module.app, host="0.0.0.0", port=8000)

    except Exception as e:
        print(f"Error running compatible backend: {e}")
        # Fallback to the standalone server
        print("Falling back to standalone server...")
        run_standalone_server()

def run_standalone_server():
    """Run the standalone server we created earlier"""
    try:
        from http.server import HTTPServer, BaseHTTPRequestHandler
        import json
        import urllib.parse

        class TodoBackendHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                parsed_path = urllib.parse.urlparse(self.path)
                path = parsed_path.path

                # Set CORS headers
                self.send_response(200)
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
                self.send_header('Content-Type', 'application/json')

                if path == '/' or path == '/api':
                    response = {
                        "message": "Todo API is running (Standalone Server)",
                        "status": "running",
                        "version": "1.0.0",
                        "python_version": "standalone-compatible"
                    }
                elif path == '/health':
                    response = {
                        "status": "healthy",
                        "api": "todo-api-standalone",
                        "version": "1.0.0"
                    }
                elif path.startswith('/api/tasks'):
                    response = {
                        "tasks": [],
                        "message": "Backend running in standalone mode"
                    }
                elif path.startswith('/api/auth'):
                    response = {
                        "user": None,
                        "authenticated": False
                    }
                else:
                    self.send_response(404)
                    response = {"error": "Not Found"}

                self.end_headers()
                self.wfile.write(json.dumps(response).encode())

            def do_POST(self):
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)

                self.send_response(200)
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
                self.send_header('Content-Type', 'application/json')
                self.end_headers()

                response = {"status": "success", "message": "Request received by standalone server"}
                self.wfile.write(json.dumps(response).encode())

            def do_OPTIONS(self):
                self.send_response(200)
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
                self.end_headers()

        server_address = ('0.0.0.0', 8000)
        httpd = HTTPServer(server_address, TodoBackendHandler)
        print('Starting standalone backend server on http://localhost:8000')
        print('This is a fallback server due to Python 3.14 dependency issues.')
        httpd.serve_forever()

    except Exception as e:
        print(f"Error running standalone server: {e}")
        print("Please ensure Python 3.11.14 is properly installed and activated.")

if __name__ == "__main__":
    print(f"Running with Python {sys.version}")

    # Change to backend directory
    os.chdir(Path(__file__).parent)

    # Create compatible backend
    create_compatible_backend()

    # Try to run the compatible backend
    run_compatible_backend()