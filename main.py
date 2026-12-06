#!/usr/bin/env python3
"""One Line, 2027 -- writes the entry sentence to entry.txt.

The entry is one bold, specific, falsifiable prediction about Bitcoin in
2027: a price level with a number in it, no hedging, one sentence, one
call. The program is deterministic: same bytes on every run, no network,
no randomness, no clock, no environment input beyond the output directory.
"""

import os
import sys

# The entry. One sentence, one prediction, one number.
ENTRY = (
    "Bitcoin tops $250,000 in 2027, and everyone who called it dead "
    "in 2026 will swear they saw it coming."
)

MAX_CHARS = 200

# Hedge words the brief's spirit bans: a call with a spine never hedges.
BANNED_HEDGES = (
    "might", "could", "probably", "may", "perhaps", "likely",
    "maybe", "possibly", "potentially",
)


def check_entry(text):
    """Self-check gate: the text must satisfy the bounty gate.

    Raises ValueError with a loud message on any violation, so a bad
    entry can never be written out silently.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) < 1:
        raise ValueError("entry is empty")
    # One sentence: exactly one sentence-terminating full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    # No newline or control characters: the file holds a single line.
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains control characters")
    # A call with a spine has a real number in it: a price, a threshold,
    # a date. Without a digit the line is a vibe, not a prediction.
    # (The years 2027/2026 don't count -- every entry mentions 2027.)
    numbered = text.replace("2027", "").replace("2026", "")
    if not any(ch.isdigit() for ch in numbered):
        raise ValueError("entry contains no number beyond the year: "
                         "a call needs a real figure")
    # No hedging: "might", "could", "probably" and friends are banned.
    lowered = text.lower()
    for hedge in BANNED_HEDGES:
        if hedge in lowered.split():
            raise ValueError("entry hedges with %r" % hedge)
    # Must be encodable as UTF-8 (the gate reads it as UTF-8 text).
    text.encode("utf-8")
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
