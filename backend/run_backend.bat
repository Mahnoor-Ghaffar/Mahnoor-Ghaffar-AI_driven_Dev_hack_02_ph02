@echo off
REM run_backend.bat - Script to run the backend server

echo Starting backend server...

REM Check if virtual environment exists
if not exist "venv_py311" (
    echo Virtual environment not found.
    echo Please run setup_backend.bat first.
    exit /b 1
)

REM Activate virtual environment
call venv_py311\Scripts\activate.bat

REM Run the backend server
echo Starting backend server on http://localhost:8000
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000