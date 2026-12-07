#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, no network, no randomness.
"""

import os
import sys

ENTRY = (
    # The joke: entanglement's instant reply, read as a time-travel offence,
    # ends with the machine apologising in both timelines at once.
    "My entangled partner replied 0.4 seconds before I sent the message. "
    "The lab tech wrote me up for time travel, so I apologised in both "
    "timelines at once."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
