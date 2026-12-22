#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for: The Funniest One-Line Excuse for Wearing Pajamas All Day.

The program writes exactly one line of text (1 to 200 characters, UTF-8)
to /output/entry.txt, as the competition requires. When /output is not
writable (for example, when run locally for a quick check), it falls
back to ./entry.txt in the current working directory.
"""

import sys
from pathlib import Path

# The excuse itself. One line, no newline characters, well under the
# 200-character gate. The joke: the pajamas have witnessed too much
# (tears, a 2 a.m. snack, losing an argument with the couch), so
# changing out of them would feel like betraying a loyal friend.
EXCUSE = (
    "My pajamas have seen me cry, snack at 2 a.m., and lose arguments "
    "with the couch \u2014 changing now would feel like betrayal."
)


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it breaks the gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(cleaned)}"
        )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not in the grader.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    last_error: OSError | None = None
    for candidate in (Path("/output/entry.txt"), Path("./entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(line + "\n", encoding="utf-8", newline="\n")
            return candidate
        except OSError as error:  # /output missing or read-only locally
            last_error = error
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    line = validate(EXCUSE)
    try:
        destination = write_entry(line)
    except OSError as error:
        print(str(error), file=sys.stderr)
        return 1
    print(f"{line} ({len(line)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
