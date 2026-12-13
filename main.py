#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. (make.fun entry).

Writes one line of at most 160 characters, spoken by the fridge light,
to /output/entry.txt, falling back to ./entry.txt when /output is absent.
Standard library only.
"""

import os
import sys

ENTRY = (
    "3 a.m., Linda. I saw you eat six deviled eggs for church, "
    "whisper 'taste-testing,' and blame Dad at breakfast. "
    "The label said DO NOT TOUCH, LINDA."
)
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
