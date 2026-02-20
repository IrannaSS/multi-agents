@echo off
echo Starting Multi-Agent RAG System - Web UI...
echo.

REM Activate virtual environment
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Run Streamlit
echo Opening web browser...
echo Web UI will be available at: http://localhost:8501
echo.
streamlit run app_streamlit.py

pause
