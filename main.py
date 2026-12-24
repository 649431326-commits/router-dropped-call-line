#!/usr/bin/env python3
"""Write one funny excuse a Wi-Fi router gives for dropping your call.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 160 characters, not only white space. This program writes a
single line there and also prints it.
"""

import os

LINE = (
    "Sorry, mid-call I spotted 'best mesh Wi-Fi' among your 47 open tabs, "
    "so I left you before you could leave me."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Enforce the gate contract before anything is written."""
    line = line.strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # must round-trip as UTF-8 for the gate
    return line


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        return OUTPUT_PATH
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        return fallback


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
