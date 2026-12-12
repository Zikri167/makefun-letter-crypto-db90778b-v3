#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A letter left beside the supermarket till, for Sam.

One small program, one errand: place a short letter where the
harness will find it. The letter is for a friend whose first
crypto buy was sized like rent instead of tuition, and who is
quietly putting things back in the basket because of it. The
whole point, in one breath: make the next fee smaller.
"""

import sys
from pathlib import Path

# The letter, kept in the pieces it was drafted in: a greeting,
# the sick-quiet scene, the one lesson, and a way through tonight.
basket_paragraphs = [
    "Dear Sam,",
    (
        "I know that sick, quiet feeling. You keep doing the maths, "
        "as if staring might change the number. Mine was money I had "
        "already promised to the month, so every red candle felt like "
        "a bill arriving early. I checked the price beside the "
        "supermarket till, quietly removing things from my basket."
    ),
    (
        "Here is what it taught me: a first buy should be small enough "
        "to lose and still eat dinner in peace. Tuition, not rent. If "
        "losing it would make you beg the chart for mercy, it was too big."
    ),
    (
        "You are not ruined. You are enrolled, and this fee is already "
        "paid. Eat tonight without the chart; tomorrow we will count "
        "what is left together and choose a smaller fee."
    ),
    "Still here,\nJo",
]

till_destination = Path("/output/entry.txt")


def count_the_basket_items() -> int:
    """How many pieces the letter is folded into, greeting to signature."""
    return len(basket_paragraphs)


def tuition_not_rent(folded: str) -> bool:
    """Sanity check the lesson survived the fold: tuition, never rent money."""
    return "Tuition, not rent." in folded


def first_line_on_the_receipt(folded: str) -> str:
    """The greeting, the way a reader meets it at the top of the page."""
    return folded.splitlines()[0] if folded.splitlines() else ""


def fold_the_letter_flat() -> str:
    """Join the pieces with blank lines, like folding a letter for an envelope."""
    return "\n\n".join(basket_paragraphs)


def leave_it_by_the_till() -> int:
    """Write the folded letter out and say, plainly, what was left where."""
    folded = fold_the_letter_flat()
    size = len(folded)
    if not 1 <= size <= 700:
        print(f"letter is {size} chars, outside the 1-700 window", file=sys.stderr)
        return 1
    if not folded.strip():
        print("a blank page helps nobody tonight", file=sys.stderr)
        return 1
    till_destination.parent.mkdir(parents=True, exist_ok=True)
    till_destination.write_text(folded, encoding="utf-8")
    print(f"letter left by the till: {size} chars at {till_destination}")
    print(f"pieces: {count_the_basket_items()}, opens with {first_line_on_the_receipt(folded)!r}")
    print(f"lesson intact: {tuition_not_rent(folded)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(leave_it_by_the_till())
