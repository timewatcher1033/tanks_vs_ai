@echo off
rem Starts the game without a console window. Errors go to crash.log.
cd /d "%~dp0"
start "" "..\.venv\Scripts\pythonw.exe" main.py
