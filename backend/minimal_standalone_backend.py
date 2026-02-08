#!/usr/bin/env python3
"""
Pure Python HTTP server for the backend - no external dependencies
This serves as a placeholder until proper Python version is installed
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
from pathlib import Path
import sqlite3
import os

class TodoBackendHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path

        # Set CORS headers
        self.send_cors_headers()

        if path == '/' or path == '/api':
            self.send_json_response({
                "message": "Todo API is running (Minimal Python Server)",
                "status": "running",
                "version": "1.0.0",
                "python_version": "3.14-compatible-placeholder"
            })
        elif path == '/health':
            self.send_json_response({
                "status": "healthy",
                "api": "todo-api-minimal-server",
                "version": "1.0.0"
            })
        elif path.startswith('/api/tasks'):
            # Placeholder for tasks endpoint
            self.send_json_response({
                "tasks": [],
                "message": "Backend needs Python 3.11 for full functionality",
                "hint": "Install Python 3.11.14 and run setup_backend.bat"
            })
        elif path.startswith('/api/auth'):
            # Placeholder for auth endpoint
            self.send_json_response({
                "user": None,
                "message": "Authentication not available - install Python 3.11.14",
                "hint": "Install Python 3.11.14 and run setup_backend.bat"
            })
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path

        # Set CORS headers
        self.send_cors_headers()

        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)

        if path.startswith('/api/tasks'):
            self.send_json_response({
                "status": "error",
                "message": "Backend needs Python 3.11 for full functionality",
                "hint": "Install Python 3.11.14 and run setup_backend.bat"
            })
        elif path.startswith('/api/auth'):
            self.send_json_response({
                "status": "error",
                "message": "Authentication not available - install Python 3.11.14",
                "hint": "Install Python 3.11.14 and run setup_backend.bat"
            })
        else:
            self.send_error(404, "Not Found")

    def send_cors_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.send_header('Content-Type', 'application/json')

    def send_json_response(self, data):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

def run_server(port=8000):
    server_address = ('0.0.0.0', port)
    httpd = HTTPServer(server_address, TodoBackendHandler)
    print(f'Starting minimal backend server on http://localhost:{port}')
    print('This is a placeholder server due to Python 3.14 dependency issues.')
    print('For full functionality, install Python 3.11.14 and run setup_backend.bat')
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()