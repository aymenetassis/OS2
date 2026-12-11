@echo off
setlocal
cd /d "%~dp0"
echo [ProcessFlow] Checking Python...
where py >nul 2>nul
if errorlevel 1 (
  where python >nul 2>nul
  if errorlevel 1 (echo Python 3.10+ is required. Install from https://python.org & pause & exit /b 1)
  set PY=python
) else (set PY=py -3)
for /f "tokens=2" %%V in ('%PY% --version 2^>^&1') do set VER=%%V
echo [ProcessFlow] Found Python %VER%
if not exist venv (echo [ProcessFlow] Creating virtual environment... & %PY% -m venv venv)
call venv\Scriptsctivate.bat
python -m pip install -r requirements.txt
if not exist .env (
  copy /Y .env.example .env >nul
  echo [ProcessFlow] Optional Gemini setup: edit .env and set GEMINI_API_KEY.
)
echo [ProcessFlow] Starting at http://127.0.0.1:3000
start "" http://127.0.0.1:3000
python app.py
pause
