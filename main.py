#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note.

Writes one line to /output/entry.txt: a hilariously polite note
for the colleague who left exactly two drops in the pot.
"""

import os
import sys

# The note. Polite on the surface, blade underneath: gratitude for a
# "museum exhibit" of coffee, then the quiet sting that everyone
# else must brew again. Specific detail (two drops, the pot) and a
# quick laugh, kept family-friendly and well under 180 characters.
NOTE = (
    "Per my last sip: thanks for leaving exactly two drops in "
    "the pot — a generous museum exhibit of coffee that once "
    "was. The rest of us will brew a fresh pot. Again."
)


def main() -> int:
    """Write the note as a single UTF-8 line, no trailing newline."""
    output_path = "/output/entry.txt"
    parent = os.path.dirname(output_path)
    os.makedirs(parent, exist_ok=True)
    # Guard the contract: one line, 1-180 characters.
    assert 1 <= len(NOTE) <= 180
    assert "\n" not in NOTE and "\r" not in NOTE
    data = NOTE.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(data)
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
