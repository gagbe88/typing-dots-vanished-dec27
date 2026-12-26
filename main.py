#!/usr/bin/env python3
"""make.fun entry: The Dots Typed a Novel, Then Retired.

Writes the funniest thought while watching typing dots blink out.
"""

from pathlib import Path

ENTRY = (
    "Forty minutes of blinking dots, my tea gone cold, charger at 4 percent, then "
    "nothing all evening, and by morning: 'sorry, wrong chat.'"
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    out.joinpath("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
