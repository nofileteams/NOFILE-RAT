with open("txt/name.txt", "r", encoding="utf-8") as f:
    name = f.read().strip()

with open("index.ps1", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("[:]name[:]", name)

with open("index.ps1", "w", encoding="utf-8") as f:
    f.write(content)