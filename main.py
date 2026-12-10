"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY recipe recreating the Baccarat Rouge 540 scent at home
from its public notes to <output_dir>/entry.txt. Standard library only,
no network, no randomness, fully deterministic.
"""

import os
from pathlib import Path

RECIPE = (
    "BACCARAT ROUGE 540 - HOME RECIPE (inspired-by blend, not the "
    "commercial formula)\n\n"
    "Makes 10 mL eau de parfum. You need perfumer's alcohol, a 10 mL "
    "dark-glass spray bottle and a pipette.\n\n"
    "BLEND - drops into the bottle, in this order:\n"
    "Top: saffron absolute 2, jasmine absolute 6.\n"
    "Heart: amberwood 8, ambergris tincture 4 (or ambroxan 4).\n"
    "Base: fir balsam 3, cedarwood Atlas 5, sugar-cane accord 2 "
    "(ethyl maltol 10%), oakmoss absolute 1.\n\n"
    "MAKE: Add the drops in order, swirling after each group. Top up "
    "with perfumer's alcohol to 10 mL. Cap, shake 30 seconds, label with "
    "the date.\n\n"
    "MACERATE: 4 weeks in a cool dark cupboard; shake gently once a week. "
    "Sharp at first; by week 2 the saffron-amberwood spine rounds out, "
    "by week 4 the base settles.\n\n"
    "WEAR: 2 sprays on pulse points (wrists, behind ears). Patch-test one "
    "wrist first and wait a day. Lasts 6-8 hours; one extra spray at most.\n\n"
    "STORE: Upright, cool and dark; use within 12 months. Buy the "
    "absolutes and ambroxan from a perfumery supplier."
)


def main() -> None:
    # The sealed gate accepts 1-1000 characters of non-whitespace text.
    stripped = RECIPE.strip()
    if not stripped or len(stripped) > 1000:
        raise ValueError("recipe must be 1-1000 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
