#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the one-sentence late excuse to out/entry.txt.
"""

from pathlib import Path

ENTRY = "I left on time, but my sat-nav developed stage fright, spent twenty minutes whispering 'recalculating', then pulled into a layby and retired on the spot."


def validate_entry(text: str) -> str:
    """Enforce the competition gate: one sentence, 1-199 chars."""
    entry = text.strip()
    if entry != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not entry:
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main() -> int:
    entry = validate_entry(ENTRY)
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    tmp_path = out_path.with_suffix(".tmp")
    tmp_path.write_text(entry, encoding="utf-8")
    tmp_path.replace(out_path)
    print(f"wrote {out_path} ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
