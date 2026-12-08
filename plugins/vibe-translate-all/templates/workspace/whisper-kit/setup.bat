@echo off
setlocal
cd /d "%~dp0"
echo ===== Whisper setup (CPU) =====

set "PY="
where py >nul 2>nul
if %errorlevel%==0 set "PY=py -3"
if not defined PY (
  where python >nul 2>nul
  if %errorlevel%==0 set "PY=python"
)
if not defined PY goto nopython
%PY% --version >nul 2>nul
if errorlevel 1 goto nopython

echo [1/3] Creating virtual environment...
if not exist venv\Scripts\python.exe (
  %PY% -m venv venv
  if errorlevel 1 goto fail
)

echo [2/3] Installing faster-whisper...
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\python.exe -m pip install faster-whisper "av==18.1.0"
if errorlevel 1 goto fail

echo [3/3] Downloading model (medium, about 1.5 GB, first time only)...
venv\Scripts\python.exe -c "from faster_whisper import WhisperModel; WhisperModel('medium', device='cpu', compute_type='int8'); print('Model ready.')"
if errorlevel 1 goto fail

echo.
echo Setup complete. Drag audio/video files onto transcribe.bat to transcribe.
pause
exit /b 0

:nopython
echo.
echo Python 3.9+ was not found.
echo Install it from https://www.python.org/downloads/ and CHECK "Add python.exe to PATH", then run setup.bat again.
pause
exit /b 1

:fail
echo.
echo Setup failed. Check the messages above.
pause
exit /b 1
