@echo off
echo ============================================================
echo Multi-Agent RAG System - Windows Setup Script
echo ============================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.11+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Python found!
python --version

REM Create virtual environment
echo.
echo [2/5] Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created!
) else (
    echo Virtual environment already exists!
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo.
echo [4/5] Installing dependencies...
echo This may take a few minutes...
pip install --upgrade pip
pip install -r requirements.txt

REM Create .env file
echo.
echo [5/5] Creating configuration file...
if not exist .env (
    copy .env.example .env
    echo .env file created! You can edit it to customize settings.
) else (
    echo .env file already exists!
)

REM Create necessary directories
if not exist data mkdir data
if not exist logs mkdir logs

echo.
echo ============================================================
echo Setup Complete! 
echo ============================================================
echo.
echo IMPORTANT: Before running the application, you need to:
echo.
echo 1. Install Ollama:
echo    - Download from: https://ollama.ai/download
echo    - Install and run Ollama
echo.
echo 2. Pull the LLM model:
echo    - Open a new terminal
echo    - Run: ollama pull mistral:7b
echo    - (Or use: ollama pull llama3.2:3b for a smaller model)
echo.
echo 3. Start the application:
echo    - Run: run.bat
echo.
echo ============================================================
pause
