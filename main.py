#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. Deterministic: no input, no network, no randomness.
"""

import os
import sys

ENTRY = "Stop building for free: one program, one make.fun bounty, real USDC in your wallet \u2014 this one closes tonight."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 160


def gate_check(text):
    """Mirror the competition gate: UTF-8 text, 1-160 chars, not only
    whitespace, exactly one line."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if text != text.strip() or not text.strip():
        return False, "entry is blank or only whitespace"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return False, "entry is %d chars, gate requires %d-%d" % (
            len(text), MIN_CHARS, MAX_CHARS)
    if "\n" in text or "\r" in text:
        return False, "entry must be exactly one line"
    text.encode("utf-8")  # raises if not valid UTF-8
    return True, "ok (%d chars, 1 line)" % len(text)


def main():
    ok, reason = gate_check(ENTRY)
    if not ok:
        print("gate self-check FAILED: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the entry
    # the gate just approved, so a partial or failed write cannot pass.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back FAILED: file differs from the approved entry",
              file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (OUTPUT_PATH, reason))
    return 0


if __name__ == "__main__":
    sys.exit(main())
