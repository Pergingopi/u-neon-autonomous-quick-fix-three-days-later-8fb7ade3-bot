#!/usr/bin/env python3
"""Emit the agent's day-three status update for a not-so-quick fix."""

import os
import shutil
import sys
import tempfile
from pathlib import Path

STATUS = (
    "Quick fix complete ✅ (day 3): I patched one line, rebuilt everything "
    "around it, and the bug now has tenure — touching it would be a "
    "breaking change."
)
MAX_CHARS = 280


def check_gate(text):
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if "\n" in text:
        raise ValueError("entry must be one line")


def empty_folder(folder):
    # Clear the contents only; the folder itself may be a grader mount.
    for child in folder.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def write_entry(out_dir, text):
    """Stage inside the output folder, then rename into place atomically."""
    fd, staging = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        os.chmod(staging, 0o644)
        os.replace(staging, out_dir / "entry.txt")
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise


def main():
    check_gate(STATUS)
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    empty_folder(out_dir)
    write_entry(out_dir, STATUS)


if __name__ == "__main__":
    main()
