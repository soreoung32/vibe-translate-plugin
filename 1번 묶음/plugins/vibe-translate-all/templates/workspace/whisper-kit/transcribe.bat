@echo off
setlocal
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo Run setup.bat first.
  pause
  exit /b 1
)
if "%~1"=="" (
  echo Drag and drop audio/video files onto this file.
  pause
  exit /b 1
)
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
venv\Scripts\python.exe transcribe.py %*
echo.
pause
