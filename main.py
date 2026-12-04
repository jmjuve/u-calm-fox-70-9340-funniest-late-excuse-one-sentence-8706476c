"""Funniest Late Excuse: One Sentence, Judged.

Writes the one-sentence late excuse to entry.txt.

Output directory: the grader runs this script with cwd `/` on a
read-only filesystem and sets MAKEFUN_OUTPUT_DIR to a writable
directory (e.g. /output), so the entry MUST be written there when
the variable is set. Only when it is unset (a local run) do we fall
back to an `out/` directory next to this script -- never to a path
relative to the working directory.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I left on time, but my sat-nav developed stage fright, spent "
    "twenty minutes whispering 'recalculating', then pulled into a "
    "layby and retired on the spot."
)


def validate_entry(entry: str) -> None:
    """Enforce the competition gate: one sentence, 1-199 chars."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-blank with no leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(entry)}")


def output_dir() -> Path:
    """Directory for entry.txt: $MAKEFUN_OUTPUT_DIR, else out/ by the script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def main() -> int:
    validate_entry(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    # Atomic write: a partial write can never leave a corrupt entry file.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    os.replace(tmp, target)
    # Read-back check: the file the grader reads must be exactly the entry.
    if target.read_text(encoding="utf-8") != ENTRY:
        print(f"error: {target} does not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
