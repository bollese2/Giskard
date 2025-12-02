@echo off
REM Quick setup script for LLM Quickstart

echo ======================================================================
echo LLM Quickstart - Setup
echo ======================================================================
echo.

REM Check if API key is set
if "%OPENAI_API_KEY%"=="" (
    echo [ERROR] OpenAI API key is not set!
    echo.
    echo Please set your OpenAI API key:
    echo   Option 1: Set temporarily for this session:
    echo     set OPENAI_API_KEY=sk-your-api-key-here
    echo.
    echo   Option 2: Set in PowerShell:
    echo     $env:OPENAI_API_KEY = "sk-your-api-key-here"
    echo.
    echo   Option 3: Edit this script and uncomment the line below:
    REM set OPENAI_API_KEY=sk-your-api-key-here
    echo.
    echo Get your API key from: https://platform.openai.com/api-keys
    echo ======================================================================
    pause
    exit /b 1
)

echo [OK] OpenAI API key is set
echo.
echo Running LLM Quickstart...
echo.

REM Run the script with conda
"C:\Users\bolle\miniconda3\Scripts\conda.exe" run -n giskard python llm_quickstart.py

echo.
echo ======================================================================
echo Script execution completed
echo ======================================================================
pause
