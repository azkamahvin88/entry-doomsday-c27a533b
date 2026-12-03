#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line naming the day the world ends, with a short funny
reason, to <output_dir>/entry.txt.

The output directory is MAKEFUN_OUTPUT_DIR when set, otherwise /output
(the harness path). The file is one UTF-8 line plus a trailing newline.

Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "February 29, 2028: leap day files for overtime, the calendar "
    "collapses, and time clocks out for good."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
