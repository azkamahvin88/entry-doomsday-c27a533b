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
    # Gate check: the entry must be exactly one line, 1-200 chars.
    # LINE is 101 chars, inside the gate. The trailing "\n" is written
    # separately (f.write(LINE + "\n")), so it is not part of the line
    # itself and cannot push the line length out of the gate.
    assert 1 <= len(LINE) <= 200, f"entry line out of gate: {len(LINE)} chars"
    assert "\n" not in LINE, "entry line must not contain a newline"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
