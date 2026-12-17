@echo off
rem Starts the game WITH a console window to see errors.
cd /d "%~dp0"
"..\.venv\Scripts\python.exe" main.py
pause
