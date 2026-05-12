@echo off
:start
python main.py
echo Bot stopped, restarting in 5 seconds...
timeout /t 5 /nobreak >nul
goto start