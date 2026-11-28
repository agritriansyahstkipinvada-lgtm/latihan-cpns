@echo off
title Server Latihan CPNS
cd /d "%~dp0"
echo Server latihan CPNS berjalan. Buka http://localhost:8010 di browser.
echo Tekan Ctrl+C atau tutup jendela ini untuk berhenti.
python -m http.server 8010 --bind 127.0.0.1
pause
