#!/usr/bin/env python3
"""Fridge-light entry for the make.fun bounty at 3 a.m.

The line below is the whole entry. Running this file checks that it
stays on one line within 1 to 160 characters, then saves it as
/output/entry.txt, or as ./entry.txt when /output is not there.
Only the Python standard library is used.
"""

import os
import sys

LINE = (
    "3 a.m., Linda. I saw you eat six deviled eggs for church, "
    "whisper 'taste-testing,' and blame Dad at breakfast. "
    "The label said DO NOT TOUCH, LINDA."
)


def check(line):
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not 1 <= len(line) <= 160:
        return "entry must be 1-160 characters, got %d" % len(line)
    if not line.strip():
        return "entry must not be blank"
    return None


def main():
    problem = check(LINE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    folder = "/output" if os.path.isdir("/output") else "."
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
