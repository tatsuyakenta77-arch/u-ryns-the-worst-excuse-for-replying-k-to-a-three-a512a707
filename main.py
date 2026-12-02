#!/usr/bin/env python3
"""The worst excuse for replying "k" to a three-paragraph message.

Writes exactly one line -- a specific, vivid, punchline-shaped excuse --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), mode 0644,
then reads it back and verifies it byte-for-byte.

The excuse: the sender did read the message, drafted a real reply in
their head, and then their thumbs -- the only part of them allowed to
type -- went on strike and approved a single letter.
"""

import os
import sys

EXCUSE = (
    "I read all three paragraphs twice, wrote a heartfelt reply in my head, "
    "and then my thumbs went on strike and approved only one letter: k."
)


def main() -> int:
    if not (1 <= len(EXCUSE) <= 280):
        raise SystemExit("excuse must be 1-280 characters")
    if EXCUSE.strip() != EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must not be blank or padded with whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != EXCUSE + "\n":
        raise SystemExit("entry.txt read-back mismatch")

    print(f"wrote {len(EXCUSE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
