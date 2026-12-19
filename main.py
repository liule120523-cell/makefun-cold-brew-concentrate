"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one recipe, at most 180 characters, to entry.txt in the
output directory: a home cold brew concentrate a beginner can
repeat with a kitchen scale, a jar and a paper filter.

Craft, from this bounty's judge brief (exact grams, grind cue,
steep time, dilution ratio and one pro secret first; ratio
precision, repeatability, flavour balance and clear ordered
steps next; numbers and order over adjectives) and the visible
titles of this crowded field (80g to 640g, 16 hours, no squeeze
and 100g, 1:5, 16h, never squeeze are saturated; full texts are
withheld, so only titles and the brief were used): the steep is
100g of coarse coffee to 600g of cold filtered water, a 1:6
concentrate, ground to raw-sugar size so a beginner can see the
grind, stirred for a timed 10 seconds, covered and fridged for
16 hours, paper-filtered, then diluted 1:1.5 over ice for a
balanced final cup. The pro secret is integrated into the mix
rather than appended as a vague tip: exactly 0.3g of salt goes
in the jar with the coffee and water, and the closing words say
why it is there -- it cuts bitterness without making the cup
taste salty at this dilution.
"""

import os
from pathlib import Path

MAX_CHARS = 180

ENTRY = (
    "100g coarse coffee (raw-sugar size) + 600g cold filtered "
    "water + 0.3g salt in jar; stir 10 sec, cover, fridge 16h. "
    "Paper-filter; dilute 1:1.5 over ice. Salt cuts bitterness."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # Exact ratio first, per the brief: 100g coffee to 600g water
    # is a 1:6 concentrate, with the grind cue a beginner can see.
    if not entry.startswith("100g coarse coffee (raw-sugar size)"):
        raise ValueError("entry must open with grams and grind cue")
    # Ordered steps, each with its number: the salt secret in the
    # jar, a timed stir, the fridge steep, the paper filter and
    # the dilution ratio, in the order a brewer does them.
    steps = (
        "600g cold filtered water",
        "0.3g salt in jar",
        "stir 10 sec, cover, fridge 16h",
        "Paper-filter; dilute 1:1.5 over ice",
    )
    for step in steps:
        if step not in entry:
            raise ValueError(f"entry must keep the step {step!r}")
    positions = [entry.index(step) for step in steps]
    if positions != sorted(positions):
        raise ValueError("steps must run water, salt, steep, dilute")
    # The secret explained last, in plain words: why the salt is
    # in the jar, so the recipe reads balanced, not bitter.
    if not entry.endswith("Salt cuts bitterness."):
        raise ValueError("entry must end on the salt secret")
    if entry.count("salt") != 1 or entry.count("Salt") != 1:
        raise ValueError("salt is named in the mix and the payoff")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
