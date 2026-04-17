import os, random
n = str(random.randint(10**7, 10**8 - 1))
os.rename("log/main.py", f"log/{n}.py")