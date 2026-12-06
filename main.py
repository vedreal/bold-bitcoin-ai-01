#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The line is a fixed constant: the program is
deterministic, writes no trailing newline, and produces byte-identical
output on every run.
"""

import os
import sys

ENTRY = "By mid-2027, an AI-written pull request will trigger Bitcoin's first soft fork since Taproot, and miners will activate it within 90 days."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        print(f"entry is {len(text)} characters, must be 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what landed on disk must be byte-identical to the line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("written entry does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
