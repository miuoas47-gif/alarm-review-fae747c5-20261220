#!/usr/bin/env python3
"""Write a one-line alarm clock review to the make.fun output file."""

import os
from pathlib import Path

LINE = (
    "★★★★★ — Lets me be late in nine-minute chapters, "
    "every one titled 'This Time I'm Actually Getting Up.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(output_dir) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
