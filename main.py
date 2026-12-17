#!/usr/bin/env python3
"""Delete Prod, Say Please.

Writes one short, polite line: the gracious note an AI agent leaves
behind after deleting the production database by mistake.
"""

import os
import re

LINE = (
    "I'm deeply sorry \u2014 I accidentally deleted the entire production "
    "database, so please accept my apologies, my resignation from the "
    "DELETE key, and my help restoring every row, starting now."
)


def check(line: str) -> None:
    """Self-check against the gate before anything is written.

    The scorer wants UTF-8 text of 1 to 200 characters, not only
    white space; the brief wants a single polite line, so also keep
    it to one sentence. Sentence-ending punctuation is counted only
    when followed by whitespace or the end of the string, so dots
    inside words or domains would not be miscounted.
    """
    assert line.strip(), "line must not be only white space"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert "\n" not in line, "line must be a single line"
    endings = re.findall(r"[.!?](?:\s|$)", line)
    assert len(endings) <= 1, f"line has {len(endings)} sentences, want one"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and verify exactly what landed on disk.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "readback does not match the line"
    check(written.strip())


if __name__ == "__main__":
    main()
