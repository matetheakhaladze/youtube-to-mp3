@echo off
cd /d "%~dp0"
python -m pip install -U yt-dlp >nul
python bulk_mp3.py links.txt
pause
