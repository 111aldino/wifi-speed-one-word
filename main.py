"""One Word for Your Wi-Fi Speed Right Now — Make Fun bounty entry.

Writes one unforgettable word for the current Wi-Fi speed plus a punchy
note (max 8 words / 100 chars, 180 chars total) to /output/entry.txt.
"""

import os

ENTRY = "Constipated — One photo, three birthdays, still pushing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
