#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only,
no network access.
"""

import os

JOKE = (
    "The office printer only jams on urgent documents, so I addressed "
    "my resignation letter to the printer instead of my boss."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
