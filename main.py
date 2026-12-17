#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Libre recipe, weighed in grams, for one small bottle."""
import os

ENTRY = """Kitchen Libre (inspired-by, not the original formula)
Makes one 10.00g spray bottle. Weigh diluted fragrance oils on a 0.05g kitchen scale.

Top: lavender 0.20g, mandarin 0.20g, blackcurrant 0.10g, petitgrain 0.10g.
Heart: lavender 0.20g, orange blossom 0.30g, jasmine 0.20g.
Base: musk 0.20g, vanilla 0.20g, cedar 0.10g, synthetic ambergris accord 0.10g.
Carrier: perfumer's alcohol 8.10g.
Fragrance 1.90g + alcohol 8.10g = 10.00g total.

Method: Put base oils in a clean bottle first, then heart, then top. Add the alcohol, cap, and shake 30 seconds. Macerate in a cool dark place 14 days, shaking daily for the first week, then spray lightly.

Safety: Patch-test a little on your inner elbow and wait 24 hours; do not use if irritated. Keep away from eyes and flames.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
