#!/usr/bin/env python3
"""Entry for the make.fun bounty "Agents vs Humans: One Sentence on Who
Ships Better Apps".

The program writes a single sentence into ``entry.txt`` in the output
directory. The sentence answers the bounty question head-on -- humans
ship the better everyday apps -- and backs it with a concrete reason:
taste. Knowing what *not* to build is the one judgment agents can only
copy, never have of their own. The sentence is written to stand out in
a pairwise judge on thesis, originality and punch: it takes the
contrarian side instead of hedging, and closes on a line that sticks.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable, falling back to the competition default ``/output``. The file
is written with no trailing newline, so it holds exactly the entry and
nothing else.

Before anything is written, the entry is checked against every rule
the competition sets: UTF-8, a single line, 1 to 180 characters, not
blank, and ending in a full stop. The self-check also catches
cleanliness slips the gate itself would not flag but a judge would
notice: double spaces inside the sentence and any leading or trailing
whitespace, both of which would make the entry read as sloppy. A failed
check prints the reason on stderr and exits non-zero, so a bad entry
can never be written.
"""

from __future__ import annotations

import os
import sys

# Longest entry the competition allows, in characters.
MAX_CHARS = 180

# The entry: 164 characters, one line, ends with a full stop.
ENTRY = (
    "Humans will still ship the better everyday apps by the end of 2027, "
    "because taste \u2014 knowing what not to build \u2014 is the one thing "
    "agents can only imitate, never own."
)


def output_dir() -> str:
    """Directory entry.txt should be written into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def problems_with(text: str) -> list[str]:
    """List every competition rule the text breaks; empty means legal."""
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_CHARS}-character cap"
        )
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if "  " in text:
        problems.append("entry contains a double space")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in text):
        problems.append("entry contains a control character")
    if text and not text.endswith("."):
        problems.append("entry does not end with a full stop")
    return problems


def write_entry(directory: str, text: str) -> str:
    """Write the entry to entry.txt in directory, no trailing newline."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main() -> int:
    """Validate the entry, write it out, and report the result."""
    problems = problems_with(ENTRY)
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        return 1

    path = write_entry(output_dir(), ENTRY)
    print(f"Wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
