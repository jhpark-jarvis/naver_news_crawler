@echo off
setlocal
cd /d "%~dp0"
python init_db.py
start "news crawler" cmd /k python crawler.py
start "news notifier" cmd /k python telegram_send.py
endlocal
