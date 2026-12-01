#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — a cat's grievance.

The cat's human watches videos of other cats on the cat's own couch,
while the cat sits right there, available, in 4K. The joke lands on the
grievance itself: the human scrolls past living, breathing, higher-
definition cat content that is already in the room. Pure Python stdlib:
main.py writes the one line to /output/entry.txt for the sealed gate
(1-140 characters, one line) and reads it back to confirm what landed,
then reports the line and its size on stdout for the run log.
"""

import os

ENTRY = "You watch videos of other cats. On my couch. While I sit here, available, in 4K."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 140:
        raise SystemExit("entry line must be 1-140 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")
    print(f"entry.txt: {len(line)} chars, {len(content.encode('utf-8'))} bytes")
    print(line)


if __name__ == "__main__":
    main()
