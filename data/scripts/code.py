with open("txt/code.txt", "r", encoding="utf-8") as src:
    data = src.read()

with open("index.ps1", "w", encoding="utf-8") as dst:
    dst.write(data)