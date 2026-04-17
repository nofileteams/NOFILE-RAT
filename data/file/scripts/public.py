import os
import time
import shutil

src = r"C:\Users\Public\Downloads\main.py"
dst_dir = r"nofile-load"
dst = os.path.join(dst_dir, "main.py")

while not os.path.exists(src):
    time.sleep(0.5)

os.makedirs(dst_dir, exist_ok=True)
shutil.move(src, dst)