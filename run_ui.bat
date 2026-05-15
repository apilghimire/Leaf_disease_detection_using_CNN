@echo off
REM Rice Leaf Disease Detection - Quick Launch Script for Windows

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║     🌾 RICE LEAF DISEASE DETECTION - LAUNCHER 🌾          ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if .venv exists
if not exist ".venv" (
    echo ❌ ERROR: Virtual environment not found!
    echo    Expected: .venv directory
    echo.
    echo 📋 Create it with:
    echo    python -m venv .venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo 📦 Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if streamlit is installed
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Streamlit not found. Installing...
    pip install -q streamlit
)

echo ✅ Environment ready!
echo.

REM Run verification
echo 🔍 Running setup verification...
python verify_setup.py

if errorlevel 1 (
    echo.
    echo ⚠️  Setup verification failed!
    echo    Please fix the issues above and try again
    pause
    exit /b 1
)

echo.
echo 🚀 Launching Streamlit application...
echo    Local URL: http://localhost:8501
echo.
echo 💡 Press Ctrl+C to stop the application
echo.

REM Launch Streamlit
streamlit run app.py

pause
