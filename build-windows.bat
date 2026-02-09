@echo off
:: JobTrack Pro Ultimate - Windows Build Script
:: Requirement: Node.js must be installed and in the PATH.

echo Starting Windows Build for JobTrack Pro Ultimate...

:: 0. Force close any running instances and clear locks
echo Closing running instances and clearing lingering processes...
taskkill /F /IM "jobtrack-pro-ultimate.exe" /T 2>nul
taskkill /F /IM "electron.exe" /T 2>nul
taskkill /F /IM "node.exe" /T 2>nul
timeout /t 2 /nobreak >nul

:: Special Check: OneDrive Lock Detection
if "%CD%" leq "C:\Users\%USERNAME%\OneDrive" (
    echo [CRITICAL] Project is in a OneDrive folder!
    echo OneDrive often locks 'app.asar' while it tries to sync.
    echo Please PAUSE OneDrive Syncing before running this build.
    echo.
)

:: 1. Aggressive Lock Breaking via PowerShell
echo Cleaning previous distribution (with lock-breaking)...
powershell -Command "& { $count = 0; while (Test-Path 'electron\dist') { try { Remove-Item -Recurse -Force 'electron\dist' -ErrorAction Stop; break } catch { if ($count -gt 10) { Write-Host '[ERROR] Folder is still locked. Please restart your computer.' -ForegroundColor Red; exit 1 }; Write-Host 'Waiting for file locks to release... (Attempt '$count')'; Start-Sleep -Seconds 1; $count++ } } }"
if %ERRORLEVEL% NEQ 0 (
    pause
    exit /b %ERRORLEVEL%
)

:: Ensure a fresh start if folder exists
if exist electron\dist (
    ren electron\dist dist_locked_%random% 2>nul
)

:: 1. Sync Capacitor
echo Syncing Capacitor Electron...
call npx cap sync electron

:: 2. Navigate to Electron folder
cd electron

:: 3. Run Build
echo Generating Executable (.exe)...
call npm run electron:make

:: 4. Finish
echo.
echo ===================================================
echo Build Complete! Check the 'electron/dist' folder.
echo ===================================================
pause
