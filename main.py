import os
os.makedirs("/output", exist_ok=True)
line = "Five more minutes and I swear I'll become a morning person, starting tomorrow, which is legally a different person."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
