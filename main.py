"""Keys locked one line, 123 of 200 characters (make.fun entry)."""

import os

ENTRY = "I heard you tell Marcus at 9:15 that I was definitely in your coat, and I was not about to correct you from the fruit bowl."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
