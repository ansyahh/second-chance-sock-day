"""Write one tiny invented holiday to /output/entry.txt.

The holiday is assembled from its two required parts -- a name and a
one-line way to celebrate it today -- then checked against the
140-character gate before anything is written.
"""

import os

NAME = "Second-Chance Sock Day"
CELEBRATION = (
    "wear the odd sock you've been saving, and let one small "
    "unfinished thing be happily good enough today"
)


def build_holiday() -> str:
    if not NAME.strip() or not CELEBRATION.strip():
        raise ValueError("a tiny holiday needs both a name and a celebration")
    line = f"{NAME}: {CELEBRATION}."
    if not 1 <= len(line) <= 140:
        raise ValueError(f"holiday is {len(line)} characters, outside 1-140")
    if "\n" in line or line != line.strip():
        raise ValueError("holiday must be exactly one clean line")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_holiday())


if __name__ == "__main__":
    main()
