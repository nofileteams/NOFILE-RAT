@echo off
color B
cls
python3 scripts\copy.py
powershell -ExecutionPolicy Bypass -File "pwsh\windows.ps1"
python3 scripts\move.py
python3 scripts\view.py
exit