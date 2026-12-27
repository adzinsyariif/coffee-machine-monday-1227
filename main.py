#!/usr/bin/env python3
"""Write one coffee-machine Monday excuse to /output/entry.txt."""
import os

LINE = (
    "Sorry I'm slow this Monday: the beans unionized overnight and "
    "won't be ground down until they've had their own coffee first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
