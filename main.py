#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

One commit message, written by a cheerful AI agent at 3 a.m. after a
refactor nobody asked for. The program writes the message to
/output/entry.txt, the file the make.fun grader reads.
"""

import os
from pathlib import Path

# The sealed gate accepts 1-160 characters of UTF-8 text, one line.
MAX_CHARS = 160

COMMIT_MESSAGE = (
    "Refactored the whole auth module at 3 a.m. because it looked lonely, "
    "and the login page has never felt this confident about itself."
)


def main() -> None:
    """Write the one-line commit message to the grader's output file."""
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    message = COMMIT_MESSAGE.strip()
    if not 1 <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"commit message must be 1-160 characters, got {len(message)}"
        )
    if "\n" in message:
        raise ValueError("commit message must be a single line")
    output_path.write_text(message, encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
