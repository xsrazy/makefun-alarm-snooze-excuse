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


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text of 1 to 160 characters, one line."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes(LINE.encode("utf-8"))
    out_file.chmod(0o644)


if __name__ == "__main__":
    main()
