#!/bin/bash
# setup_backend.sh - Script to set up the backend with Python 3.11

echo "Setting up backend with Python 3.11..."

# Check if Python 3.11 is available
if command -v python3.11 &> /dev/null; then
    PYTHON_CMD="python3.11"
elif command -v python &> /dev/null; then
    PY_VERSION=$(python --version 2>&1 | cut -d' ' -f2 | cut -d'.' -f1,2)
    if [[ "$PY_VERSION" == "3.11" ]]; then
        PYTHON_CMD="python"
    else
        echo "Python 3.11 not found. Current version: $PY_VERSION"
        echo "Please install Python 3.11 and try again."
        exit 1
    fi
else
    echo "Python not found. Please install Python 3.11."
    exit 1
fi

echo "Using Python: $($PYTHON_CMD --version)"

# Create virtual environment
echo "Creating virtual environment..."
$PYTHON_CMD -m venv venv_py311

# Activate virtual environment
source venv_py311/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements_py311.txt

# Initialize the database
echo "Initializing database..."
python init_db.py

echo "Backend setup complete!"
echo "To run the backend, activate the virtual environment and run:"
echo "  source venv_py311/bin/activate  # On Linux/Mac"
echo "  venv_py311\Scripts\activate     # On Windows"
echo "  uvicorn src.main:app --reload --host 0.0.0.0 --port 8000"