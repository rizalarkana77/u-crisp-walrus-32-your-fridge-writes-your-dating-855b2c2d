"""A dating profile written by the fridge.

The evidence is inventoried like a shelf audit: three mustards
(optimism), wilted spinach (ambition, expired), and one mystery
container kept since March. A human would call that hoarding.
The fridge, writing the profile, calls it loyalty -- and lands
the punchline on commitment, the one thing dating profiles
usually have to beg for.
"""

import os
import sys

LIMIT = 280

LINE = (
    "Single and loyal: three mustards, wilted spinach, and a mystery "
    "container kept since March \u2014 commitment is not his problem."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
