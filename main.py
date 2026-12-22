#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny excuse for wearing pajamas all day to entry.txt."""

import os
import sys

LINE = (
    "These aren't pajamas, they're my emotional support pants \u2014 "
    "they saw the 2 a.m. fridge raid, kept the crumbs as evidence, "
    "and still refuse to testify."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the one-line entry gate."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(cleaned)}")
    # Ensure the text round-trips as UTF-8 before writing it anywhere.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(line: str) -> str:
    """Write the validated line, preferring /output/entry.txt."""
    text = validate(line) + "\n"
    candidates = [os.path.join("/output", "entry.txt"), os.path.join(".", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            return path
        except OSError as exc:
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt: {last_error}")


def main() -> int:
    path = write_entry(LINE)
    print(f"{LINE} ({len(LINE)} chars) -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
