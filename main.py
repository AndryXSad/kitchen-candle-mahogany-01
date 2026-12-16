"""Write one original inspired-by Mahogany Teakwood candle recipe.

The blend is built only from the public notes (rich mahogany, black
teakwood, dark oak, frosted lavender). Amounts are weighable and
consistent: 7 + 6 + 3 + 2 = 18 g of fragrance, which is 10% of the
180 g of soy wax, for a 198 g total fill.
"""

import os
from pathlib import Path

ENTRY_LINES = [
    'Kitchen Candle: Mahogany Teakwood-Inspired',
    "An original blend from Bath & Body Works' public notes — not its formula.",
    "One 240 ml jar, 7 cm across: 180 g soy container wax + 18 g fragrance (10% of wax weight; 198 g total). Candle-safe oils: 7 g rich mahogany, 6 g black teakwood, 3 g dark oak, 2 g frosted lavender — woods first, oak for depth, lavender a cool lift, never floral. Wick: one 1.5 g pre-waxed tabbed cotton wick for a 7 cm jar. Weigh, don't eyeball.",
    '1. Stick wick dead-centre in a clean, dry, warmed jar.',
    '2. Melt wax in a jug set in simmering water to 75°C; never over direct heat.',
    '3. Off heat, cool to 60°C, add blend, stir slowly 2 minutes.',
    '4. At 55°C pour slowly down the side; centre wick, tap out bubbles. Cool undisturbed 24 hours; heat-gun sinkhole smooth.',
    '5. Lid and cure 10 days; trim wick to 6 mm, and let the first burn melt to the edge (2–3 hours).',
    'Safety: burn on a heatproof surface, never leave unattended, and stop when 1 cm of wax remains.',
]
ENTRY = "\n".join(ENTRY_LINES) + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destination = (
        Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
