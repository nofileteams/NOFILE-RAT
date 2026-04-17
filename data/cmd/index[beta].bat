@echo off
color B
:loop
python scripts\code.py
python scripts\replace.py
pause
goto loop
exit