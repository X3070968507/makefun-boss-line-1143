#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line to Your Boss You'd Never Send — make.fun bounty entry.

Draft notes (draft 1):
- Brief: ONE line, <=200 chars, the line you'd say to your boss with no
  consequences. Name the exact moment; specific beats generic. Judged
  pairwise on humour, specificity, relatability.
- Strategy: stack three instantly recognisable moments into one breath —
  the 2:14am ping, the final_v7_REAL rename, and the Monday all-hands
  where the work reappears under the boss's name — then land a short
  punchline naming the boss's only real skill.
- Draft 1 line (193 chars): credit-theft framing with a "Save As is your
  whole leadership style" closer. Works, but reads like a narration about
  the boss rather than a line said TO the boss, and "eye for detail"
  spends characters without adding a laugh.
- Revision plan: switch to direct address with sarcastic gratitude
  ("Thanks for the 2:14am ping..."), keep all three moments, tighten the
  closer to a deadpan verdict. Target 150-195 chars, one line, no newline
  inside the line itself.

Revision notes (draft 2, final):
- Direct address now: sarcastic "Thanks for..." is the voice of a line
  actually said to the boss's face, which the brief asks for.
- Added the extra humiliation beat everyone recognises: being thanked
  for "supporting" the vision that was your own work an hour earlier.
- Closer cut to a deadpan verdict — "chief, that's just Save As" —
  shorter and colder than draft 1's "whole leadership style" summary.
- Final line: exactly 181 characters, one line, no internal newline,
  within the 1-200 gate.
"""

import os

LINE = (
    "Thanks for the 2:14am ping to rename my final_v7_REAL to "
    "final_YOURS, present it at Monday's all-hands as your 'vision', "
    "and thank us for supporting it — chief, that's just Save As."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
