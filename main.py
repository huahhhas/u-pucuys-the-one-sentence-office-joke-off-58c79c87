#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: write one original office-life joke,
exactly one sentence, under 200 characters, to /output/entry.txt."""

import os

JOKE = "I put 'per my last email' in my out-of-office reply, so now even my vacation is passive-aggressive."


def validate(joke):
    """Gate check: exactly one sentence, 1-199 chars, ending in a period."""
    assert 1 <= len(joke) <= 199, f"joke must be 1-199 chars, got {len(joke)}"
    assert joke.endswith("."), "joke must end with a period"
    assert joke.count(".") == 1, "joke must contain exactly one period"
    assert not any(c in joke for c in "!?"), "joke must not contain ! or ?"


def main():
    validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == JOKE, "written entry does not match the joke"


if __name__ == "__main__":
    main()
