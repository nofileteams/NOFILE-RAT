import os
import time
import shutil

src = r"C:\Users\Public\Downloads\log.txt"
dst_dir = r"log"
dst = os.path.join(dst_dir, "log.txt")

while not os.path.exists(src):
    time.sleep(0.5)

os.makedirs(dst_dir, exist_ok=True)
shutil.move(src, dst)