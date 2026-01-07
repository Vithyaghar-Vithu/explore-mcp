# Setup Script for MCP Task Analytics
# Run this script to set up the backend environment

Write-Host "🚀 MCP Task Analytics - Backend Setup" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($pythonVersion -match "Python 3\.1[1-9]") {
    Write-Host "✅ Python version OK: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "❌ Python 3.11+ required. Current: $pythonVersion" -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host ""
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($?) {
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to create virtual environment" -ForegroundColor Red
    exit 1
}

# Activate virtual environment
Write-Host ""
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Install dependencies
Write-Host ""
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($?) {
    Write-Host "✅ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Create .env file
Write-Host ""
Write-Host "Creating .env file..." -ForegroundColor Yellow
if (Test-Path .env) {
    Write-Host "⚠️  .env file already exists, skipping..." -ForegroundColor Yellow
} else {
    Copy-Item .env.example .env
    Write-Host "✅ .env file created from template" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠️  IMPORTANT: Edit .env and add your ANTHROPIC_API_KEY" -ForegroundColor Yellow
    Write-Host "   Get your API key from: https://console.anthropic.com/" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "======================================" -ForegroundColor Cyan
Write-Host "✅ Backend setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Edit .env and add your ANTHROPIC_API_KEY" -ForegroundColor White
Write-Host "2. Start Huly Server:     python mcp_servers\huly_server.py" -ForegroundColor White
Write-Host "3. Start Analytics Server: python mcp_servers\analytics_server.py" -ForegroundColor White
Write-Host "4. Start Main App:        cd app && uvicorn main:app --reload" -ForegroundColor White
Write-Host ""
