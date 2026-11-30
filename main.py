#!/usr/bin/env python3
"""The Funniest Deadline Excuse -- make.fun entry.

Writes one line, the funniest deadline excuse, to /output/entry.txt.
Python 3.13, standard library only. Deterministic: same output every run.
No network, no clock reads, no files outside the repo except the
grader's output path /output/entry.txt.
"""

import os

ENTRY = "My brain's 'do not disturb' was on, but 'doom scroll' had admin rights"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: read back and enforce the gate (UTF-8, 1-120 chars,
    # not only whitespace) so a bad write fails loudly instead of
    # silently producing an invalid entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry mismatch: written text differs from ENTRY")
    if not 1 <= len(written) <= 120:
        raise SystemExit(f"entry length {len(written)} outside 1-120 chars")
    if not written.strip():
        raise SystemExit("entry is only whitespace")


if __name__ == "__main__":
    main()
