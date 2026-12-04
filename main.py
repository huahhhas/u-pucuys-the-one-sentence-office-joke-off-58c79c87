#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: write one original office-life joke,
exactly one sentence, under 200 characters, to /output/entry.txt."""

import os

JOKE = "I put 'per my last email' in my out-of-office reply, so now even my vacation is passive-aggressive."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
