import shutil, os

src = r"C:\Users\Public\Downloads\main.py"
dst = os.path.join("file", "main.py")

if os.path.exists(src):
    shutil.move(src, dst)