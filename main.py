#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun one-liner entry.

Writes a single short sentence — the funniest excuse for arriving late
to a meeting — to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR when set, otherwise ./out. The gate requires UTF-8
text of 1 to 199 characters.
"""

import os
import sys

ENTRY = (
    "I left on time, but my sat-nav developed stage fright, spent twenty "
    "minutes whispering 'recalculating', then pulled into a layby and "
    "retired on the spot."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
