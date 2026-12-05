#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Deterministic: writes the same single roast line to /output/entry.txt
on every run. Python 3 standard library only, no network access.
"""

import os

LINE = (
    "My Wi-Fi shows full bars and the loyalty of a cat: "
    "gone the second I need it, back like nothing happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
