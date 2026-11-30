@echo off
rem One-click start for Windows. Nothing to install. Options are passed on, e.g. start.bat -Port 8001
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0serve.ps1" %*
if errorlevel 1 pause
