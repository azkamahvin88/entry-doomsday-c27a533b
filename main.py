#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction (revision for round 2).

Writes a single line naming the day the world ends, with a short funny
reason, to <output_dir>/entry.txt.

The output directory is MAKEFUN_OUTPUT_DIR when set, otherwise /output
(the harness path). The file is one UTF-8 line plus a trailing newline.

Stdlib only, no network, deterministic.

Revision note: the round-1 line (leap day, "files for overtime") was beaten
head-to-head by this line in duels run against the published judge brief
(see STUDY.md). The new joke is a scenario, not a calendar pun: Tax Day
means an audit, and the audit ends with the universe itself repossessed.
"""

import os

LINE = (
    # April 15, 2030 is a Monday, so Tax Day falls on the 15th itself
    # (no weekend shift): the date in the joke is the real Tax Day.
    "April 15, 2030: the IRS audits the universe, finds the books "
    "don't balance, and repossesses reality."
)


def main() -> None:
    # Gate check: the entry must be exactly one line, 1-200 chars.
    # LINE is 100 chars, inside the gate. The trailing "\n" is written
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
