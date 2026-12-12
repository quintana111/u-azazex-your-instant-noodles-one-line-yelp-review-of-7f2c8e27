"""Write the locked one-line entry to the resolved output path.

Output resolution order:
1. ``MAKEFUN_OUTPUT_DIR`` (the entry file is placed inside that directory).
2. ``OUTPUT_PATH`` (used exactly as given).
3. The first command-line argument (a directory receives the entry file
   inside it; any other path is used exactly as given).
4. The default ``/output/entry.txt`` location.
"""

import os
import sys
from pathlib import Path

ENTRY = "★★☆☆☆ You tore me open at 2:13 a.m., whispering 'last one this week' to my two empty brothers already in the bin. We all heard you lie."


def resolve_output_path() -> Path:
    makefun_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_output_dir:
        return Path(makefun_output_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)

    if len(sys.argv) > 1:
        arg = Path(sys.argv[1])
        if arg.is_dir():
            return arg / "entry.txt"
        return arg

    return Path("/output/entry.txt")


def main() -> None:
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
