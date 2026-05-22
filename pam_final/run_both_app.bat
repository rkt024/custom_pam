@echo off

echo Starting Email app on port 8502...
start cmd /k "venv\Scripts\python.exe -m streamlit run email_app.py --server.port 8502"

timeout /t 2 >nul

echo Starting PAM DOLMA on port 8512...
start cmd /k "venv\Scripts\python.exe -m streamlit run app.py --server.port 8512"

echo.
echo ==========================================
echo   Both Streamlit apps are running!
echo ==========================================

pause