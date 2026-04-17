@echo off
color B
:loop
cls

python3 scripts\public.py
python3 scripts\execute.py
python3 scripts\move.py
python3 scripts\rename.py
powershell -ExecutionPolicy Bypass -File "code.ps1"

goto loop