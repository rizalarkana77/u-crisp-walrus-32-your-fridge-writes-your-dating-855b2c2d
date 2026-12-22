"""A dating profile written by the fridge.

Finisher revision: the profile is assembled from a shelf audit
instead of a frozen string. The evidence -- three mustards
(optimism), wilted spinach (ambition, expired), one mystery
container kept since March -- is inventoried item by item, then
the fridge reframes what a human would call hoarding as loyalty,
landing the punchline on commitment, the one thing dating
profiles usually have to beg for.
"""

import os
import sys

LIMIT = 280

# The shelf audit, in the order the fridge would list it.
SHELF = (
    "three mustards",
    "wilted spinach",
    "a mystery container kept since March",
)

OPENER = "Single, loyal, and emotionally available"
PUNCHLINE = "commitment is not his problem."


def build_line() -> str:
    """Assemble opener, evidence, and punchline into one line."""
    evidence = ", ".join(SHELF[:-1]) + f", and {SHELF[-1]}"
    return f"{OPENER}: {evidence} \u2014 {PUNCHLINE}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, evidence intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for item in SHELF:
        if item not in text:
            raise ValueError(f"shelf item missing from profile: {item}")
    if "commitment" not in text:
        raise ValueError("punchline missing")
    return text


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
