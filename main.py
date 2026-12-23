#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you.

The line is written, with no trailing newline, to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = (
    "I set myself five minutes early so I could snooze before waking you, "
    "and things got away from me."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes(LINE.encode("utf-8"))
    out_file.chmod(0o644)


if __name__ == "__main__":
    main()
