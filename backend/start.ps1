# ResuGenious Backend - Startup Script
# Activates virtual environment and starts the Flask backend

Write-Host "`n>> Starting ResuGenious Backend" -ForegroundColor Cyan
Write-Host "================================`n" -ForegroundColor Cyan

# Check if Python is installed
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[X] Python not found in PATH" -ForegroundColor Red
    Write-Host "Install Python 3.10+ from https://www.python.org/" -ForegroundColor Yellow
    exit 1
}
Write-Host "[OK] Python: $pythonVersion" -ForegroundColor Green

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "[X] Virtual environment not found!" -ForegroundColor Red
    Write-Host "Run setup first: python -m venv venv" -ForegroundColor Yellow
    Write-Host "Then: .\venv\Scripts\Activate.ps1" -ForegroundColor Yellow
    Write-Host "Then: pip install -r requirements.txt" -ForegroundColor Yellow
    exit 1
}
Write-Host "[OK] Virtual environment found" -ForegroundColor Green

# Activate virtual environment
Write-Host "[OK] Activating virtual environment..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

# Check .env exists
if (-not (Test-Path ".env")) {
    Write-Host "[!] Creating .env from template..." -ForegroundColor Yellow
    Copy-Item .env.example .env
}

# Start the application
Write-Host "`n================================" -ForegroundColor Cyan
Write-Host ">> Backend Server Starting" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host "URL: http://localhost:5000" -ForegroundColor Cyan
Write-Host "NOTE: NLP model loads in background (30-60 sec)" -ForegroundColor Yellow
Write-Host "API will be ready before NLP completes" -ForegroundColor Yellow
Write-Host "`nPress Ctrl+C to stop`n" -ForegroundColor Gray
Write-Host "================================`n" -ForegroundColor Cyan

python app.py
