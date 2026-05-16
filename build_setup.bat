@echo off
setlocal

set "NO_PAUSE=0"
if /I "%~1"=="--no-pause" set "NO_PAUSE=1"

call .\build_exe.bat --no-pause
if errorlevel 1 (
    echo EXE build basarisiz.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

set "ISCC_EXE="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC_EXE=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not defined ISCC_EXE if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC_EXE=%ProgramFiles%\Inno Setup 6\ISCC.exe"

if not defined ISCC_EXE (
    echo Inno Setup 6 bulunamadi.
    echo Kurulum icin: https://jrsoftware.org/isdl.php
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

"%ISCC_EXE%" ".\installer\Kicad-Cheetos.iss"
if errorlevel 1 (
    echo Setup build basarisiz.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

echo.
echo Setup hazir: releases\Kicad-Cheetos-Setup.exe
if "%NO_PAUSE%"=="0" pause
