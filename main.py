#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt. Pure standard library, no network, no input.
"""

import os

ENTRY = "I've been at one percent for twenty minutes \u2014 I'm not dying, I'm milking the applause."


def validate(line: str) -> None:
    """Enforce the sealed gate locally: 1-200 chars, one line, no padding."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Exactly the line, no trailing newline: the file holds only the line.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
