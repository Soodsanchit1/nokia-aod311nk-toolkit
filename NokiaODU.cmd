@echo off
rem NokiaODU launcher (Windows). Keeps the working directory on this folder so
rem oduroot_key and nokiaodu.json are found next to the script.
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel%==0 (
  py -3 "%~dp0NokiaODU.py" %*
) else (
  python "%~dp0NokiaODU.py" %*
)
exit /b %errorlevel%
