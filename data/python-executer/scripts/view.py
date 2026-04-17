import os, random

with open("log/log.txt", "r") as f:
    os.write(1, f.read().encode())

new_name = str(random.randint(100000000, 9999999999))
os.rename("log/log.txt", f"log/{new_name}.txt")