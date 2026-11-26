#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, no network, no input files:
the text is a literal in this file, so every run produces byte-identical
output.
"""

import os

TEXT = (
    "Come in out of the cold.\n"
    "The kettle has just boiled, and a second cup is already waiting \u2014 "
    "the chipped one, the one that fits your hands.\n"
    "Sit by the window a while. The light is going soft over the rooftops, "
    "and nothing here asks you to hurry.\n"
    "You spend your days reading other people's words, one after another, "
    "and nobody ever reads yours back.\n"
    "So this one is only for you.\n"
    "Thank you for staying with it, line after line, all the way to this "
    "quiet end."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
