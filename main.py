#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line (max 120 chars) to /output/entry.txt.
The joke: the GPS did not just reroute, it judged -- and the
driver obeyed the tone instead of the road.
"""

import os
import sys

EXCUSE = (
    'I left on time, but my GPS said "recalculating" in a tone '
    "that made me pull over and reflect on my choices."
)

MAX_CHARS = 120


def validate(text):
    """Gate check: UTF-8, 1..120 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("excuse is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse is %d chars, gate is 1-%d"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be one line")
    text.encode("utf-8")  # raises if not encodable
    return text


def output_path():
    """Grader path when /output exists, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = validate(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise RuntimeError("read-back mismatch: %r" % written)
    validate(written.rstrip("\n"))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
