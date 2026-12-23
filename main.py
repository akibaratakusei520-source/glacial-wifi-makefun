"""One word for this Wi-Fi, plus a seven-word note."""
import os

LINE = "Glacial — my video call aged into a painting."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
