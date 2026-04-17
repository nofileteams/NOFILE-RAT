import shutil
import os

src = "file"
dst_dir = "zip"
os.makedirs(dst_dir, exist_ok=True)
shutil.make_archive(os.path.join(dst_dir, "file"), "zip", src)