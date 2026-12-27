import os

LINE = "Five more minutes and I swear I'll become a morning person, starting tomorrow, which is legally a different person."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
