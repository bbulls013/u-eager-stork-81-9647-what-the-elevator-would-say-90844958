#!/usr/bin/env python3
"""What the Elevator Would Say — one funny line in an elevator's own voice.

Writes a single deterministic line (1-120 characters) to entry.txt
inside OUTPUT_DIR (falling back to the current directory) and prints it.
Standard library only; no network, no randomness, no input.
"""

import os

LINE = (
    "Ding! Floor 9. My limit's 1,500 pounds, "
    "but your awkward silence is the heaviest thing in here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
