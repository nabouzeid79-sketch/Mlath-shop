@echo off
cd /d "%~dp0"
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting Malath website...
echo Open on your phone: http://YOUR-PC-IP:5050
echo Open on this PC:    http://localhost:5050
echo.
python app.py
pause
