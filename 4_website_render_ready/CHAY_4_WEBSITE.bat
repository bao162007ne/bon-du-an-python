@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>nul
  if errorlevel 1 (python -m venv .venv) else (py -3 -m venv .venv)
  if errorlevel 1 goto error
)
".venv\Scripts\python.exe" -m pip install -r requirements-local.txt
if errorlevel 1 goto error
".venv\Scripts\python.exe" run_all.py
if errorlevel 1 goto error
exit /b 0
:error
echo.
echo Khong the khoi dong. Kiem tra Python, Internet va thong bao loi.
pause
exit /b 1
