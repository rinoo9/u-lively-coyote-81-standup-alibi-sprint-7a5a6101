#!/usr/bin/env python3
"""Write the funniest excuse for missing the morning standup to /output/entry.txt.

The joke turns the word "standup" on itself: the standing desk collapses, so
the standup becomes a horizontal meeting with the floor. One sentence, one
breath, concrete detail (the desk, the floor), payoff inside the line.
"""

import os

# Setup: the apology plus the concrete mishap.
SETUP = "Sorry I missed standup \u2014 my standing desk collapsed,"
# Payoff: the standup is still happening, just horizontally.
PUNCHLINE = " so I'm currently in a horizontal meeting with the floor."


def build_entry() -> str:
    """Assemble the excuse from its setup and its punchline."""
    entry = SETUP + PUNCHLINE
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-180")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(text: str) -> str:
    """Write the entry to /output/entry.txt and return the path."""
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> None:
    entry = build_entry()
    write_entry(entry)


if __name__ == "__main__":
    main()
