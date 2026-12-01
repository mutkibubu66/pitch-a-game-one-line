#!/usr/bin/env python3
"""Pitch a Game in One Line.

Writes one original, vivid game pitch -- exactly one line, 1-160
characters -- to /output/entry.txt and prints it to stdout.

Pure Python 3.13 standard library only. No network, no randomness,
fully deterministic.
"""

import os
import sys

PITCH = (
    "You are the royal cartographer whose maps rewrite themselves each "
    "night -- redraw the coastline before the kingdom you drew sails "
    "off the edge of the world."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

    print(PITCH)

    # Read-back assertion: the file must hold exactly one non-empty
    # line, 1-160 characters long.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert line == PITCH, "written line does not match the pitch"
    assert line.strip() == line, "pitch has leading/trailing whitespace"
    assert content == PITCH + "\n", "file must be the pitch plus one newline"
    assert all(ord(ch) < 128 for ch in line), "pitch must be plain ASCII"
    assert 1 <= len(line) <= 160, (
        f"pitch length {len(line)} outside 1-160 characters"
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
