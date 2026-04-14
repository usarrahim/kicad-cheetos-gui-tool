@echo off
setlocal

set "NO_PAUSE=0"
if /I "%~1"=="--no-pause" set "NO_PAUSE=1"

call .\build_exe.bat --no-pause
if errorlevel 1 (
    echo Portable paket icin build tamamlanamadi.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

if not exist "releases" mkdir releases

set "ARCHIVE_NAME=Kicad-Cheetos-portable.zip"
if exist "releases\%ARCHIVE_NAME%" del /f /q "releases\%ARCHIVE_NAME%"

powershell -NoProfile -ExecutionPolicy Bypass -Command "Compress-Archive -Path 'dist\Kicad-Cheetos\*' -DestinationPath 'releases\%ARCHIVE_NAME%' -Force"
if errorlevel 1 (
    echo Portable zip olusturulamadi.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

echo.
echo Portable paket hazir: releases\%ARCHIVE_NAME%
if "%NO_PAUSE%"=="0" pause
