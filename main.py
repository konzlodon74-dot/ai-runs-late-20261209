import os

ENTRY = "Sorry I'm late: I generated three excuses, ranked them, and the top result was still loading."


def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
