@echo off
rem One-click start for Windows: creates a virtual env, installs deps, runs Learno.
cd /d "%~dp0"

if not exist .venv (
    echo Creating virtual environment...
    py -3 -m venv .venv 2>nul || python -m venv .venv || goto :nopython
)
call .venv\Scripts\activate.bat
python -m pip install -q -r requirements.txt || goto :fail

rem Open the browser after the server has had a moment to start.
start "" /b cmd /c "timeout /t 3 >nul & start http://localhost:8000"
python -m uvicorn learno.main:app --reload
goto :eof

:nopython
echo Python 3.10+ not found. Install it from https://www.python.org/downloads/ (tick "Add python.exe to PATH").
pause
exit /b 1

:fail
echo Install failed - see the error above.
pause
exit /b 1
