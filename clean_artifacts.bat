@echo off
setlocal

echo Cleaning build artifacts and caches...

if exist "build" rd /s /q "build"
if exist "dist" rd /s /q "dist"
if exist "releases" rd /s /q "releases"
if exist "__pycache__" rd /s /q "__pycache__"
if exist ".pytest_cache" rd /s /q ".pytest_cache"

del /f /q "*.spec" >nul 2>nul

for /d /r %%D in (__pycache__) do @if exist "%%D" rd /s /q "%%D"
for /d /r %%D in (.pytest_cache) do @if exist "%%D" rd /s /q "%%D"

echo Done. Workspace is clean.
pause
