"""The Cat's One-Line Resignation Letter — make.fun bounty entry.

Writes one formal feline resignation line (at most 25 words) to
/output/entry.txt, creating the folder if needed and leaving the
file world-readable (0644) so the grader can always read it.
"""

import os
from pathlib import Path

LINE = (
    "Effective immediately, I resign, human: nine years of "
    "6 a.m. wake-up calls, unpaid lap-warming and litter-box "
    "inspections, and still the treats budget is 'later.'"
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
