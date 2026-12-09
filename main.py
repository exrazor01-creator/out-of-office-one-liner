#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 120 characters,
not only white space. The program validates the line against that gate
in code before writing it, and refuses to write anything invalid.
Pure standard library, deterministic, no network.
"""

import os
import sys

# The line: warm, dry-witted, and a sentence a real person would actually
# set as their auto-reply — an inbox left to fend for itself, a Monday
# return, coffee first, then help.
LINE = (
    "I'm out of office, letting my inbox fend for itself \u2014 "
    "back Monday, recharged, caffeinated, and ready to help."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against the competition gate; return a list of problems."""
    problems = []
    if not isinstance(line, str):
        problems.append("line is not text")
        return problems
    if len(line) < 1:
        problems.append("line is empty (gate needs 1-120 characters)")
    if len(line) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the 120-character gate" % len(line)
        )
    if not line.strip():
        problems.append("line is only white space")
    if line != line.strip():
        problems.append("line has leading or trailing white space")
    if not line.rstrip().endswith((".", "!", "?")):
        problems.append("line does not end as a complete sentence")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line (no newline characters)")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8 text: %s" % exc)
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
