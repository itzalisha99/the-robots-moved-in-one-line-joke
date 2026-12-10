#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — make.fun bounty
u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Deterministic, stdlib only, no network, no
randomness, no clock: the same joke every run, byte for byte.
"""

import os

JOKE = (
    "My smart lock changed the code, so now I knock and introduce "
    "myself to my own house."
)

def verify_written(path: str) -> str:
    """Re-read what was written and prove it is the gate-passing joke."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == JOKE, "written text differs from the joke"
    assert 1 <= len(text) <= 240, "written text outside the 1-240 gate"
    assert text.strip() and "\n" not in text, "written text is not one line"
    return text


def main() -> None:
    assert 1 <= len(JOKE) <= 240, f"joke is {len(JOKE)} chars, must be 1-240"
    assert JOKE.strip() == JOKE and JOKE.strip(), "joke must not be blank"
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Files the program itself writes must be readable by the grader.
    os.chmod(path, 0o644)
    written = verify_written(path)
    print(f"wrote {len(written)} chars to {path}: {written}")


if __name__ == "__main__":
    main()
