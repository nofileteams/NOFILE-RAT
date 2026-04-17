with open("txt/tr.txt", "r", encoding="utf-8") as src:
    data = src.read()

with open("txt/shared.txt", "w", encoding="utf-8") as dst:
    dst.write(data)