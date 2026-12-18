#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes one sentence (at most 280 characters) to /output/entry.txt.
The joke is the universal midnight ritual: open, find nothing, close,
and immediately reopen in case the food has changed its mind. The line
is 167 characters, one sentence, comfortably inside the 280 gate.
Deterministic, standard library only, no working-directory dependence.
"""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight, found nothing I wanted, closed it, "
    "and reopened it three seconds later in case the leftovers had used "
    "the time to reinvent themselves."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, gate is 1-280"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
