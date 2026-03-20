@echo off
cd /d "%~dp0"
echo =======================================
echo DownloadManager - Remove Task
echo =======================================
echo.
echo Removing scheduled task "DownloadManager"...

schtasks /delete /tn "DownloadManager" /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo [SUCCESS] Task deleted successfully.
    echo The automatic organization has been canceled.
) else (
    echo.
    echo [ERROR] Failed to delete the task. 
    echo It might not exist, or you may need to right-click and "Run as administrator".
)

echo.
pause
