@echo off
cd /d "%~dp0"
echo =======================================
echo DownloadManager - Task Setup
echo =======================================
echo.
echo Setting up daily scheduled task (03:00 AM)...

set MAIN_SCRIPT=%~dp0main.py
set PYTHON_EXE=python

schtasks /create /tn "DownloadManager" /tr "%PYTHON_EXE% \"%MAIN_SCRIPT%\"" /sc daily /st 03:00 /ru "%USERNAME%" /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo [SUCCESS] Task created successfully.
    echo The script will run automatically every day at 03:00 AM.
) else (
    echo.
    echo [ERROR] Failed to create the task.
    echo Please right-click this batch file and select "Run as administrator".
)

echo.
pause
