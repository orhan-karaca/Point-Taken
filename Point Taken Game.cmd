@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "game_python=.venv\Scripts\python.exe"

if not exist "%game_python%" (
    echo Setting up Point Taken...
    py -3.13 -m venv .venv 2>nul || python -m venv .venv
    if errorlevel 1 goto failed
)

fc /b requirements.txt .venv\installed.txt >nul 2>&1
if errorlevel 1 (
    "%game_python%" -c "import sys; sys.exit(sys.version_info[:2] < (3, 12))"
    if errorlevel 1 (
        echo Use 64-bit Python 3.13. See README.md for setup help.
        goto failed
    )
    echo Installing game packages. This step needs internet access.
    "%game_python%" -m pip install --only-binary=:all: -r requirements.txt
    if errorlevel 1 goto failed
    copy /y requirements.txt .venv\installed.txt >nul
)

"%game_python%" -B main.py
if not errorlevel 1 exit /b 0

:failed
echo Point Taken could not start. Check the error above and the setup steps in README.md.
pause
exit /b 1
