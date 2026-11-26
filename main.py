#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Dog Reviews the Mailman".

Writes one funny one-line review that a dog gives the mailman to
/output/entry.txt, then checks the competition gate (1-200 chars,
exactly one line, no leading/trailing whitespace, no trailing newline)
and re-reads the file from disk to verify it matches.
"""

import os

ENTRY = (
    "One star. Every day he shoves letters through MY door, "
    "never brings the squeaky toy I ordered, then acts shocked "
    "when I eat his shoe. Would bark again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry text itself.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Re-read from disk and verify byte-for-byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "re-read entry does not match"

    print(f"OK: wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
