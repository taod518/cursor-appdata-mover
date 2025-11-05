@echo off
chcp 65001 >nul
title Push to GitHub

echo ========================================
echo    Push Cursor Data Migrator to GitHub
echo ========================================
echo.

:: Check if git is initialized
if not exist ".git" (
    echo [1/5] Initializing Git repository...
    git init
    echo.
) else (
    echo [OK] Git repository exists
    echo.
)

:: Set main branch
echo [2/5] Setting main branch...
git branch -M main
echo.

:: Add remote repository
echo [3/5] Setting remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/taod518/Cursor-Data-mover.git
echo [OK] Remote repository set
echo.

:: Add files
echo [4/5] Adding files...
git add .
if %errorLevel% == 0 (
    echo [OK] Files added
) else (
    echo [ERROR] Failed to add files
    pause
    exit /b 1
)
echo.

:: Commit
echo [5/5] Committing...
git commit -m "Initial commit: Cursor Data Migrator v1.0.0"
if %errorLevel% == 0 (
    echo [OK] Committed
) else (
    echo [ERROR] Failed to commit
    pause
    exit /b 1
)
echo.

:: Push
echo ========================================
echo    Pushing to GitHub...
echo ========================================
echo.
echo Please enter your GitHub credentials:
echo    Username: taod518
echo    Password: Your Personal Access Token
echo.
echo How to get Token?
echo    1. Visit: https://github.com/settings/tokens
echo    2. Click "Generate new token (classic)"
echo    3. Select "repo" scope
echo    4. Generate and copy the token
echo.
pause
echo.

git push -u origin main

if %errorLevel% == 0 (
    echo.
    echo ========================================
    echo    SUCCESS!
    echo ========================================
    echo.
    echo Your repository is now at:
    echo    https://github.com/taod518/Cursor-Data-mover
    echo.
    echo Next steps:
    echo    1. Visit repository page
    echo    2. Add Topics tags
    echo    3. Create Release v1.0.0
    echo    4. Edit repository description
    echo.
) else (
    echo.
    echo ========================================
    echo    FAILED
    echo ========================================
    echo.
    echo Possible reasons:
    echo    1. Wrong token
    echo    2. Network issues
    echo    3. Permission issues
    echo.
    echo Check: README_GITHUB.md for help
    echo.
)

pause

