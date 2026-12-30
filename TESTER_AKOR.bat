@echo off
setlocal
cd /d "%~dp0"
set "AKOR_PYTHON=python"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 --version >nul 2>nul
  if not errorlevel 1 set "AKOR_PYTHON=py -3"
)
%AKOR_PYTHON% -X utf8 -B -m unittest discover -s tests -v
if errorlevel 1 (
  echo Akor tests failed.
  pause
  exit /b 1
)
echo Akor tests finished.
pause
