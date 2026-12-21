#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner entry.

Writes one short line of comedy -- the funniest text a grandpa would
send -- to /output/entry.txt. Deterministic: no network, no randomness.
"""

import os

# Revised line: warmth (her birthday is his password, signed like a
# letter), a small specific confusion (he has forgotten the year), and
# the twist saved for the end -- a bank lady is waiting on the answer.
LINE = (
    "I use your birthday as my password for everything, so quick — "
    "what year were you born? The bank lady is waiting. Love, Grandpa"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback if /output is not writable; the graded path
        # above remains the primary destination.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
