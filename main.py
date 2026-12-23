#!/usr/bin/env python3
"""Washing-machine excuse entry for make.fun.

Writes one line of English, 160 characters or fewer, in the washing
machine's own first-person voice: its excuse for eating one sock.

The line:
  I ate your lucky striped sock because it kept bragging it survived
  your marathon — so I made sure it didn't survive me.

Construction (why it should win the judge's pairwise games):
  * Concrete detail first: the sock is named (lucky, striped) and the
    grudge is specific (it bragged about surviving the owner's marathon).
  * Convincing machine voice: first-person, petty, settling a score —
    not a generic "it got lost" shrug.
  * Punchline in the back half: "so I made sure it didn't survive me"
    is the turn, saved for the end.
  * No stock filler, no quotation marks around the line, no explanation.
"""

import os
import tempfile

ENTRY = (
    "I ate your lucky striped sock because it kept bragging it survived "
    "your marathon \u2014 so I made sure it didn't survive me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The brief caps the line at 160 characters, one line, no trailing
    # newline: fail loudly instead of silently writing a bad entry.
    if len(ENTRY) > 160 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError(
            f"ENTRY must be one line of at most 160 characters, got {len(ENTRY)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write to a temp file in the same directory, then atomically rename,
    # so a crash mid-write can never leave a truncated entry behind.
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        # mkstemp creates the temp file mode 0600; the grader reads the
        # output as a different user, so make it world-readable (0644)
        # before the atomic rename.
        os.fchmod(fd, 0o644)
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
