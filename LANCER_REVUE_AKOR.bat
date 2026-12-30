@echo off
setlocal
cd /d "%~dp0"
set "AKOR_PYTHON=python"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 --version >nul 2>nul
  if not errorlevel 1 set "AKOR_PYTHON=py -3"
)
%AKOR_PYTHON% -X utf8 -B run_akor.py
if errorlevel 1 (
  echo.
  echo Akor preflight could not complete. Check the six sister repositories and Node.js.
  pause
  exit /b 1
)
echo.
echo Read-only review ready: "%~dp0output\REVUE_ENSEIGNANT.html"
start "" "%~dp0output\REVUE_ENSEIGNANT.html"
pause
