#!/usr/bin/env python3
"""Write one funny oversleeping excuse to /output/entry.txt.

The joke needs a believable, specific detail: the alarm is muffled
under yesterday's jeans, so half-asleep it sounds like a dryer buzzer
and the sleeper keeps folding warm towels in the dream instead of
getting up. One line, no dependencies.
"""

import os

SETUP = "Sorry, my alarm was under yesterday's jeans"
PAYOFF = "in my dream it was just the dryer buzzing, so I kept folding warm towels"
EXCUSE = f"{SETUP} — {PAYOFF}."


def build_line() -> str:
    """Return the single entry line, enforcing the 1-140 character gate."""
    line = EXCUSE
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 140, len(line)
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
