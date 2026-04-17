@echo off
color B
python3 scripts\zip.py
powershell -ExecutionPolicy Bypass -File "index.ps1"
python3 scripts\delete_zip.py
cd python-executer
cls
python3 index.py
exit