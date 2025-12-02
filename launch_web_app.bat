@echo off
REM Launch Giskard Web Interface

echo ======================================================================
echo 🐢 Giskard Web Interface
echo ======================================================================
echo.
echo Starting web application on http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ======================================================================
echo.

REM Launch Streamlit
"C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard streamlit run giskard_web_app.py

pause
