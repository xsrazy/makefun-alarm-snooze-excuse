#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you.

Gate contract: exactly one UTF-8 line of 1-160 characters, written
with no trailing newline to entry.txt inside the directory named by
MAKEFUN_OUTPUT_DIR (default /output), with file mode 0644. The joke
stays in the alarm's own voice: it snoozed first, then lost track.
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


def write_entry(line: str) -> Path:
    """Write the validated line as exact UTF-8 bytes, mode 0644."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes(line.encode("utf-8"))
    out_file.chmod(0o644)
    return out_file


def main() -> None:
    validate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
