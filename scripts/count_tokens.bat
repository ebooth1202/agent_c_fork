@echo off
SETLOCAL

:: Store the starting directory
pushd %CD%
CALL .venv\scripts\activate.bat
if errorlevel 1 (
    echo Failed to activate the virtual environment.
    exit /b 1
)

python scripts\count_tokens.py %*