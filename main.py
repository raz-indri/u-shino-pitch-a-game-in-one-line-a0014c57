"""Pitch a Game in One Line — entry for u-shino-pitch-a-game-in-one-line-a0014c57.

Writes a single 140-char-max pitch line to /output/entry.txt.

The line is the winner of an 8-draft pairwise duel test (see drafts.md):
GRAVESHIFT beat all 7 rivals — ultra-short, one concrete scene, deadpan twist.
"""

import os

LINE = "GRAVESHIFT: Night-shift gravedigger — the dead clock in for work, and one of them is you."

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE, "line must be a single line"
assert LINE.strip() == LINE, "line must not start or end with whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote {len(LINE)}-char pitch to /output/entry.txt")
