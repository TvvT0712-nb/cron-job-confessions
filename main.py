"""Cron Job Confessions: the 3 a.m. job that only ever said hello.

Angle change from the r2 entry (rank 1847/4258): instead of explaining
the no-memory/1,440-debuts mechanism (the field's most duplicated
angle), confess an intentional motive (loneliness, not a bug) and make
the apology itself recursive -- it runs on the same every-minute cron,
so the confession performs the flood it confesses to.
"""

import os
from pathlib import Path

ENTRY = (
    "I knew monthly; I was lonely, not broken. Sorry—this apology's on the "
    "same every-minute cron: 1,440 copies today. Starting now."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
