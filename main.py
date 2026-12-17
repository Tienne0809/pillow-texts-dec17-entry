#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one short funny line."""

import os

LINE = (
    "I've held your head through every bad decision, yet you still flip me "
    "over like I'm the one who needs cooling off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
