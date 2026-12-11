#!/usr/bin/env python3
"""Print one funny one-line excuse for being late to /output/entry.txt."""
import os

EXCUSE = (
    "My neighbor's 6-year-old, Wren, hid my car keys in her toy oven "
    "and charged me two cookies to preheat them back out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
