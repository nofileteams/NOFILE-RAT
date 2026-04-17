import os
import platform
import subprocess

system = platform.system()

if system == "Windows":
    subprocess.run(["index.bat"], shell=True)
elif system in ("Linux", "Darwin"):
    subprocess.run(["bash", "MAC_and_linux.sh"])