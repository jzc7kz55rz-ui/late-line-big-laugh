"""Writes one original line for a make.fun bounty to /output/entry.txt."""

import os

PARTS = [
    "My GPS said 'arriving in 2 minutes' for forty ",
    "minutes, so technically I was on time in a parallel universe.",
]
MAX_CHARS = 140  # gate: entry must be 1..140 characters


def entry_text():
    """Return the stripped entry, asserting it fits the gate."""
    text = "".join(PARTS).strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    """Write entry_text() to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
