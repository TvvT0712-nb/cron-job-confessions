"""Cron Job Confessions entry: writes one 140-character excuse."""

import os
from pathlib import Path

LINE = (
    "In my defense, I woke every minute with no memory, assumed a month "
    "had passed, and ran it again\u20141,440 debuts, zero learning."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
