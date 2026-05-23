@echo off

echo Activating virtual environment...
call venv\Scripts\activate

echo Starting Email app...

streamlit run v2.py

echo.
echo ==========================================
echo   Email app is running successfully!
echo   Open: http://localhost:8502
echo ==========================================

pause