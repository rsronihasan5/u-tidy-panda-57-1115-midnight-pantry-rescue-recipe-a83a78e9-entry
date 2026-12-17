#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one structured, multi-line recipe card to /output/entry.txt.
Standard library only. Deterministic: the same bytes on every run.
OUTPUT_DIR may override /output for local verification only; the
grader environment sets no override, so the card lands in /output.
"""

import os
import sys
from pathlib import Path

CARD = """MIDNIGHT CHILLI-PEANUT NOODLES
Serves 1 | 10 min | 1 pan + 1 bowl
INGREDIENTS: 90g spaghetti/instant noodles; 40g frozen peas
Sauce 4:2:1:1 — 40g peanut butter, 20ml soy, 10ml vinegar/lime, 10g honey/sugar
15ml oil, 2 sliced garlic cloves, 1 tsp chilli flakes; 2 tbsp peanuts/spring onion
METHOD
1. Boil noodles in 1L water + 5g salt, 1 min shy of pack time; peas in for last 60 sec. Save 120ml water, drain.
2. Whisk sauce in serving bowl; whisk in 60ml hot noodle water, 1 tbsp at a time, to double-cream consistency.
3. Heat oil on medium; fry garlic + chilli 30-45 sec to pale gold, never brown. Pour sizzling oil over sauce.
4. Add noodles, toss 60 sec, loosening with saved water 1 tbsp at a time till strands shine. Top, eat at once.
PRO TIP: Build sauce in the bowl, not the pan — peanut sauce over heat seizes gluey; off-heat tossing stays glossy.
SWAPS: Tahini for peanut butter; sriracha for flakes; 1 tsp garlic powder in sauce for fresh."""


def validate(card: str) -> None:
    """Fail loudly rather than write a card outside the gate."""
    count = len(card)  # Unicode code points, as the gate counts
    if not 1 <= count <= 1000:
        raise ValueError(f"gate: {count} characters, need 1-1000")
    if not 600 <= count <= 950:
        raise ValueError(f"brief: {count} characters, need 600-950")
    if not card.strip():
        raise ValueError("gate: card is only white space")
    if card != card.strip():
        raise ValueError("card must not carry leading/trailing whitespace")
    lines = card.splitlines()
    if len(lines) < 8:
        raise ValueError("card must be laid out across several lines")
    for marker in ("Serves 1", "INGREDIENTS:", "Sauce 4:2:1:1",
                   "METHOD", "1.", "2.", "3.", "4.",
                   "PRO TIP:", "SWAPS:"):
        if marker not in card:
            raise ValueError(f"card is missing required section: {marker}")
    # Exact quantities a tired cook can follow without guessing.
    for quantity in ("90g", "40g frozen peas", "40g peanut butter",
                     "20ml soy", "10ml vinegar", "10g honey",
                     "15ml oil", "1 tsp chilli", "1L water",
                     "120ml", "60ml", "60 sec", "30-45 sec"):
        if quantity not in card:
            raise ValueError(f"card is missing exact quantity: {quantity}")
    if card.count("PRO TIP:") != 1:
        raise ValueError("card must carry exactly one pro tip")


def main() -> int:
    validate(CARD)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the card: no trailing newline, so the character
    # count the gate sees is the count validated above (950).
    (output_dir / "entry.txt").write_text(CARD, encoding="utf-8")
    print(f"wrote entry.txt: {len(CARD)} characters, "
          f"{len(CARD.splitlines())} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
