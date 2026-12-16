#!/usr/bin/env python3
"""Write one short, funny one-liner to the grader's output file.

The joke's engine is a causal loop: a device bought to measure sleep
becomes the very thing keeping its owner awake, and the precise
numbers ($300, a score of 42, 3 a.m.) make the failure feel measured
rather than merely described. The sting is saved for the final beat.
"""

import os
from pathlib import Path

LINE = (
    "My $300 sleep tracker gave me a sleep score of 42, mostly because "
    "I stayed up until 3 a.m. refreshing it to see if I was asleep yet."
)


def main() -> None:
    # The gate accepts 1-200 characters; fail loudly here rather than
    # silently shipping an invalid entry if the line is ever edited.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"one-liner must be 1-200 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
