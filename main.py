#!/usr/bin/env python3
"""Emit one pantry-rescue recipe card as entry.txt.

The card is fixed text: no inputs, no network, no randomness, so every
run produces exactly the same bytes.
"""

from pathlib import Path

CARD = """Midnight Peanut Noodles, Any Noodle — 1 bowl, 8 minutes
Need: 85g any noodles or spaghetti, 2 tbsp peanut butter (or tahini), 1 tbsp soy sauce, 1 tsp vinegar or lime juice, 1 tsp sugar or honey, 1-2 tsp chilli crisp, hot sauce or chilli flakes.
1. Sauce first, in the bowl you will eat from: peanut butter, soy, vinegar, sugar, chilli.
2. Boil noodles until just tender — start tasting 1 minute early; midnight noodles go soft fast.
3. Before draining, add 120ml hot noodle water to the bowl. Whisk: double-cream thickness, no lumps.
4. Drain, add noodles, toss 30 seconds. Too thick? Water 1 tbsp at a time. Too thin? Rest 1 minute.
5. Taste: more vinegar for brightness, more sugar if the chilli bites.
Pro tip: no chilli crisp? Bloom 1/2 tsp chilli flakes in 1 tsp hot oil for 20 seconds — same fire, pantry only.
"""


def check_card(text):
    """Fail loudly if the card ever drifts outside the entry rules."""
    problems = []
    if not 600 <= len(text) <= 1000:
        problems.append(f"length {len(text)} is outside 600-1000 characters")
    if len(text.strip().splitlines()) < 2:
        problems.append("card must be written over several lines")
    if "Pro tip:" not in text:
        problems.append("card has lost its 'Pro tip:' line")
    if problems:
        raise SystemExit("invalid recipe card: " + "; ".join(problems))


def destination():
    """Prefer the grader's /output folder; fall back to the cwd."""
    shared = Path("/output")
    base = shared if shared.is_dir() else Path.cwd()
    return base / "entry.txt"


def main():
    check_card(CARD)
    # Write raw UTF-8 bytes so line endings and dashes never get
    # translated by platform defaults.
    destination().write_bytes(CARD.encode("utf-8"))


if __name__ == "__main__":
    main()
