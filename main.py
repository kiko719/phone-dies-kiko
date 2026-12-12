#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry for make.fun.

Writes exactly one funny line to /output/entry.txt, with no
trailing newline. Standard library only, fully deterministic.
"""

import os
import sys

LINE = (
    "My phone at 1% spent its last breath warning me it was dying, "
    "so my goodbye text died behind its own obituary."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no padding")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must use single spaces")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds %d characters" % MAX_CHARS)
    # One breath, one sentence: a single closing period, no other
    # sentence terminators hiding inside the joke.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    if any(mark in line for mark in "!?;"):
        raise ValueError("line must stay one clean sentence")
    if len(line.split()) < 8:
        raise ValueError("line is too thin to land as a joke")
    # The assigned angle has to survive any future wording tweak:
    # the dying phone, its warning, and the unsent goodbye.
    for anchor in ("1%", "warning", "goodbye text"):
        if anchor not in line:
            raise ValueError("line lost its anchor: %s" % anchor)
    return line


def main():
    line = validate(LINE)
    payload = line.encode("utf-8")
    if payload.endswith(b"\n"):
        raise ValueError("output must not end with a newline")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write bytes, not text, so no platform newline translation can
    # sneak a trailing newline or carriage return into the entry.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    # Read the file back and demand a byte-for-byte match before
    # claiming success; a half-written entry should fail loudly.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("output file does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
