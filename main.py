"""An original inspired-by Libre-style perfume recipe for one small
bottle, built from the public note families: lavender and citrus
on top, orange blossom and jasmine in the heart, warm musk below.
"""

import os

RECIPE = (
    "Inspired-by Libre, one 50 g bottle. Oils (10 g): lavender 3.0 g, "
    "mandarin 1.2 g, blackcurrant bud 0.6 g, petitgrain 0.7 g, orange "
    "blossom 1.4 g, jasmine 1.1 g, vanilla 0.8 g, cedarwood 0.6 g, "
    "white musk 0.4 g, amber accord 0.2 g. Add 38 g perfumer's alcohol "
    "and 2 g distilled water. Mix oils first, add alcohol slowly, rest "
    "sealed in the dark 14 days, shake daily, then filter into a spray "
    "bottle. Patch-test first; for personal use only."
)


def print_recipe() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")
    print(RECIPE)  # 438 characters (limit 800); oils sum to 10.0 g, bottle 50 g


if __name__ == "__main__":
    print_recipe()
