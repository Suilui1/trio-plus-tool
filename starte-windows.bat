@echo off
rem Trio+ Karten-Werkzeug starten (Windows). Doppelklick.
cd /d "%~dp0"
where py >nul 2>nul && (py -3 trio.py & goto :eof)
where python >nul 2>nul && (python trio.py & goto :eof)
echo Python 3 fehlt. Bitte von python.org installieren (Haken "Add to PATH").
pause
