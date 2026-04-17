import os
import random

src = r"file\main.py"
dst = r"file\\" + str(random.randint(10**10, 10**11 - 1)) + ".py"

if os.path.exists(src):
    os.rename(src, dst)