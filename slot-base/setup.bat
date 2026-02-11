@echo off
REM Quick Start Script for Stake Slot Base Game (Windows)

echo.
echo ================================
echo   Stake Slot - Base Game Setup
echo ================================
echo.

REM Check if Node is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo X Node.js is not installed
    echo.
    echo Please install Node.js 22.16.0 from https://nodejs.org/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
echo + Node.js: %NODE_VERSION%

REM Check if npm is installed
npm --version >nul 2>&1
if errorlevel 1 (
    echo X npm is not installed
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('npm --version') do set NPM_VERSION=%%i
echo + npm: %NPM_VERSION%
echo.

REM Install dependencies
echo Downloading dependencies...
call npm install

if errorlevel 1 (
    echo X Failed to install dependencies
    pause
    exit /b 1
)

echo + Dependencies installed
echo.

REM Show next steps
echo ================================
echo   + Setup Complete!
echo ================================
echo.
echo Next steps:
echo.
echo 1. Start development server:
echo    npm run dev
echo.
echo 2. Open browser:
echo    http://localhost:5173
echo.
echo 3. Play the game!
echo    - Click SPIN to spin
echo    - Adjust bet with +/- buttons
echo    - Try to match middle row
echo.
echo 4. Read documentation:
echo    - README_SLOT.md (quick start)
echo    - DEVELOPMENT.md (detailed guide)
echo    - EXAMPLES.md (code patterns)
echo.
echo ================================
echo   Happy gaming! (play)
echo ================================
echo.
pause
