@echo off
setlocal

set "NO_PAUSE=0"
if /I "%~1"=="--no-pause" set "NO_PAUSE=1"

set "PY_CMD="
where py >nul 2>nul && set "PY_CMD=py -3"
if not defined PY_CMD (
    where python >nul 2>nul && set "PY_CMD=python"
)
if not defined PY_CMD (
    echo Python bulunamadi. Python 3 kurup tekrar deneyin.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

if not exist ".venv" (
    %PY_CMD% -m venv .venv
)

".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Paket kurulumu basarisiz.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

".venv\Scripts\python.exe" -m PyInstaller ^
  --noconfirm ^
  --clean ^
  --name "Kicad-Cheetos" ^
  --windowed ^
  --icon "favicon.ico" ^
  --add-data "logo.png;." ^
  main.py
if errorlevel 1 (
    echo Build basarisiz.
    if "%NO_PAUSE%"=="0" pause
    exit /b 1
)

echo.
echo Build tamamlandi. EXE dosyasi: dist\Kicad-Cheetos\Kicad-Cheetos.exe
if "%NO_PAUSE%"=="0" pause
