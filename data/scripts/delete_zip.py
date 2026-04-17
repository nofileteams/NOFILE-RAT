import os
from send2trash import send2trash

path = r"zip\file.zip"

if os.path.exists(path):
    send2trash(path)