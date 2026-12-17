#!/usr/bin/env python3
"""Write the entry for The Cat's One-Line Resignation Letter (make.fun bounty u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)."""
import os
from pathlib import Path

ENTRY = 'Dear Management, I resign effective immediately: the 6 a.m. yowling was overtime, the litter box was understaffed, and the treats were promised, not paid.'
MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= MAX_WORDS, f"entry exceeds {MAX_WORDS} words"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
