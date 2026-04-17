import os
import platform
import subprocess

system = platform.system()

if system == "Windows":
    path = "file/main.py"
else:
    path = "main.py"

if os.path.isfile(path):
    cmd = "python" if system == "Windows" else "python3"
    subprocess.run([cmd, path])
else:
    pass