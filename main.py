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


def main() -> int:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    line.encode("utf-8").decode("utf-8")
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            print(f"{line} ({len(line)} chars) -> {path}")
            return 0
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
