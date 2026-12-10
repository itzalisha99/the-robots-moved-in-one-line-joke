#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one joke about robots moving in — a smart lock that changed the
code — to /output/entry.txt. The joke is a fixed string, so the output is
byte-identical on every run: no clock, no randomness, no network, no input.
"""

import os

JOKE = "My smart lock changed the code, so now I knock and introduce myself to my own house."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def check_written_entry():
    """Re-read entry.txt and prove it is the joke, one line, in the 1-240 char gate."""
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as handle:
        saved = handle.read()
    assert saved == JOKE, "entry.txt does not match the joke"
    assert 1 <= len(saved) <= 240, "entry outside the 1-240 character gate"
    assert "\n" not in saved, "entry must stay a single line"


def write_entry():
    """Write the joke to /output/entry.txt, exactly as-is, no trailing newline."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    # Make the written file itself readable to the grader; never chmod the
    # output directory itself (the grader owns it and chmodding it fails).
    os.chmod(OUT_PATH, 0o644)
    check_written_entry()


def main():
    write_entry()


if __name__ == "__main__":
    main()
