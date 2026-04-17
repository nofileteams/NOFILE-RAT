import os
import time
import subprocess

path = r"nofile-load\main.py"

while not os.path.exists(path):
    time.sleep(0.5)

with open("log.txt", "w") as f:
    subprocess.run(["python", path], stdout=f, stderr=f)