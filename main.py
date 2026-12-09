#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call for
tomorrow (Dec 10, 2026) plus the single catalyst behind it.

The call (researched Dec 9, 2026, ~23:55 WIB):
  SOL traded ~$62.70, up ~6% on the day (range $58.93-$63.27, open $59.71),
  on $3.4B of 24h volume. The $58.60 area was tested three times in three
  days (Dec 6 low $56.49, Dec 7 low $58.94, Dec 8 low $58.58) and held every
  time; buyers then reclaimed $62. The 7-day midpoint sits at $63.85. The
  mechanism: absorption at a thrice-tested support plus a volume-backed
  reclaim carries follow-through through the midpoint toward $66.20.

The text is fixed in this program, so every run - local or in the grader
sandbox - produces the exact same entry, with no network access and no
randomness. Before writing, the program self-checks the gate the sealed
scorer applies: 1-160 characters, not whitespace-only, one sentence.
"""

import os

ENTRY = (
    "SOL $66.20 tomorrow: three tests of $58.60 support were absorbed and "
    "buyers reclaimed $62 on $3.4B volume, so follow-through breaks the "
    "$63.85 7-day midpoint."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry must not be whitespace-only"
    assert text.endswith(".") and ". " not in text, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars):")
    print(text)


if __name__ == "__main__":
    main()
