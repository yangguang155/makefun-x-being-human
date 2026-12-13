#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Great graphics and snacks, but the subscription requires sleep, "
    "taxes, and pretending my back doesn't hurt after sneezing — 3/5 stars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
