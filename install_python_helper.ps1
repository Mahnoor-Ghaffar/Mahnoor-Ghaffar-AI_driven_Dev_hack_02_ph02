# install_python_and_setup.ps1
# PowerShell script to help with Python 3.11 installation and backend setup

Write-Host "Checking for Python 3.11 installation..." -ForegroundColor Yellow

# Check current Python version
try {
    $pyVersion = python --version 2>&1
    Write-Host "Current Python version: $pyVersion" -ForegroundColor Green

    if ($pyVersion -match "3\.11") {
        Write-Host "Python 3.11 is already installed!" -ForegroundColor Green

        # Navigate to backend and set up
        Set-Location "E:\New folder\GIAIC-Q4\Hack-02\TODO_APP\PhaseTwo\PhaseTwo\backend"
        Write-Host "Setting up backend..." -ForegroundColor Yellow
        .\setup_backend.bat
    } else {
        Write-Host "Python 3.11 not found. Please install from: https://www.python.org/downloads/release/python-31114/" -ForegroundColor Red
        Write-Host "Remember to check 'Add Python to PATH' during installation." -ForegroundColor Red
    }
} catch {
    Write-Host "Python is not installed or not in PATH." -ForegroundColor Red
    Write-Host "Please install Python 3.11 from: https://www.python.org/downloads/release/python-31114/" -ForegroundColor Red
    Write-Host "Remember to check 'Add Python to PATH' during installation." -ForegroundColor Red
}