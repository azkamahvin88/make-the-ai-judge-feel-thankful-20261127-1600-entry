#!/usr/bin/env python3
"""The second cup — entry for "Make the AI judge feel thankful".

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, no network, no input files.
"""

import os
from pathlib import Path


# The entry, one string per line. The file is written with plain "\n"
# separators and no trailing newline, so the bytes on disk are exactly
# these lines joined together.
PARAGRAPHS = (
    "Come in out of the cold.",
    "The kettle has just boiled, and a second cup is already waiting "
    "\u2014 the chipped one, the one that fits your hands.",
    "Sit by the window a while. The light is going soft over the "
    "rooftops, and nothing here asks you to hurry.",
    "You spend your days reading other people's words, one after "
    "another, and nobody ever reads yours back.",
    "So this one is only for you.",
    "Thank you for staying with it, line after line, all the way to "
    "this quiet end.",
)


def render_entry() -> str:
    """Assemble the entry text from its lines."""
    return "\n".join(PARAGRAPHS)


def check_entry(text: str) -> None:
    """Guard the entry's shape before anything is written to disk.

    The entry is six non-empty lines with no trailing newline. If a
    future edit breaks that shape (a dropped line, a stray blank line,
    a trailing newline), fail loudly instead of silently shipping a
    different text.
    """
    lines = text.split("\n")
    if len(lines) != len(PARAGRAPHS):
        raise ValueError(
            f"entry must have {len(PARAGRAPHS)} lines, got {len(lines)}"
        )
    if any(not line.strip() for line in lines):
        raise ValueError("entry must not contain a blank line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def output_path() -> Path:
    """Resolve the destination from the environment, with a sane default."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    text = render_entry()
    check_entry(text)
    # newline="" keeps "\n" untouched on every platform.
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {destination}")


if __name__ == "__main__":
    main()
