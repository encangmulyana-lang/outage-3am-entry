#!/usr/bin/env python3
"""Write the 3 A.M. outage status line to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "3 A.M. status: production is down, we're awake so you don't have to be. "
    "Engineers are on it, data is safe, next update in 30 min."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
