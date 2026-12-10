#!/usr/bin/env python3
"""One-sentence entry for the make.fun bounty
"Agents vs Humans: One Sentence on Who Ships Better Apps".

The program's whole job is to drop a single sentence into ``entry.txt``
in the output directory. The sentence takes a side -- humans, not agents --
and gives a concrete reason: taste, knowing what not to build, is the one
thing agents can only imitate, never own. It is written to win a pairwise
judge on thesis, originality and punch, not to hedge.

Where the file goes is decided by the ``MAKEFUN_OUTPUT_DIR`` environment
variable; when that variable is absent the competition default of
``/output`` is used. The sentence is written with no trailing newline,
so the file holds exactly the entry and nothing else.

Before writing anything, the entry is measured against the competition's
rules -- UTF-8, one line only, 1 to 180 characters, not blank, and ending
in a full stop. If any rule is broken the program says so on stderr and
exits non-zero instead of producing a bad file.
"""

from __future__ import annotations

import os
import sys

#: Longest entry the competition allows, in characters.
CHAR_LIMIT = 180

#: The entry itself. 164 characters, one line, ends with a full stop.
ENTRY_LINE = "Humans will still ship the better everyday apps by the end of 2027, because taste \u2014 knowing what not to build \u2014 is the one thing agents can only imitate, never own."


def output_directory() -> str:
    """Directory that should receive entry.txt."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def find_problems(text: str) -> list[str]:
    """Return a list of every competition rule the given text breaks.

    An empty list means the text is a legal entry.
    """
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if len(text) > CHAR_LIMIT:
        problems.append(
            f"entry is {len(text)} characters, over the {CHAR_LIMIT}-character limit"
        )
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        problems.append("entry contains a control character")
    if text and not text.endswith("."):
        problems.append("entry does not end with a full stop")
    return problems


def save_entry(directory: str, text: str) -> str:
    """Write the entry to entry.txt inside directory, no trailing newline.

    Returns the full path of the file written.
    """
    if directory:
        os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def run() -> int:
    """Validate the entry, write it out, and report what happened."""
    problems = find_problems(ENTRY_LINE)
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        return 1

    path = save_entry(output_directory(), ENTRY_LINE)
    print(f"Wrote {len(ENTRY_LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
