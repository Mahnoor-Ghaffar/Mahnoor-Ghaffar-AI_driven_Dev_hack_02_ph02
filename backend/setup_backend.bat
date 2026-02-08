@echo off
REM setup_backend.bat - Script to set up the backend with Python 3.11

echo Setting up backend with Python 3.11...

REM Check if Python 3.11 is available
python --version 2>nul
if errorlevel 1 (
    echo Python not found. Please install Python 3.11.
    exit /b 1
)

for /f "tokens=2 delims= " %%i in ('python --version 2^>^&1') do set PY_VERSION=%%i
echo Current Python version: %PY_VERSION%

REM Check if version is 3.11
echo %PY_VERSION% | findstr /C:"3.11" >nul
if errorlevel 1 (
    echo Python 3.11 not found. Current version: %PY_VERSION%
    echo Please install Python 3.11 and try again.
    exit /b 1
)

echo Using Python: %PY_VERSION%

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv_py311

REM Activate virtual environment and install dependencies
call venv_py311\Scripts\activate.bat

REM Upgrade pip
python -m pip install --upgrade pip

REM Install dependencies
echo Installing dependencies...
pip install -r requirements_py311.txt

REM Initialize the database
echo Initializing database...
python init_db.py

echo Backend setup complete!
echo To run the backend, activate the virtual environment and run:
echo   venv_py311\Scripts\activate
echo   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000