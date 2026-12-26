#!/usr/bin/env python3
"""Write the one-line battery entry to the output file."""

import os
import sys
from pathlib import Path

LINE = "12% isn't power for you; it's the budget I reserve to announce my own dramatic death."


def main() -> None:
    output = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
