#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Angle: the cat rates the human's career the way a cat would -- by lap
availability and whether the tuna budget survived -- then docks stars
for locking the bathroom door, as if feline judgment were confined to
one room. The turn lands on the last four words.
"""

import os
from pathlib import Path

LINE = (
    "★★☆☆☆ — Finally works from home, so my lap is staffed all day "
    "and the tuna budget survived; minus three stars for locking the "
    "bathroom door like I only judge him in there."
)


def check(line: str) -> None:
    if not line:
        raise ValueError("line must be non-empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 199:
        raise ValueError(f"line is {len(line)} chars; max is 199")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
