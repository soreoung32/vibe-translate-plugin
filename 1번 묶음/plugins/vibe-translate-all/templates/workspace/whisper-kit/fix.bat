@echo off
setlocal
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo venv not found. Run setup.bat first.
  pause
  exit /b 1
)
echo Installing compatible PyAV (av 18.1.0)...
venv\Scripts\python.exe -m pip install "av==18.1.0"
if errorlevel 1 (
  echo.
  echo Fix failed. Check the messages above.
  pause
  exit /b 1
)
echo.
echo Fix complete. Now drag files onto transcribe.bat again.
pause
