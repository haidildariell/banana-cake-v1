"""One Pound, One Perfect Banana Cake - entry writer.

Writes the winning recipe text to entry.txt in the output directory.
Standard library only. No network access, no subprocess use.
"""

import os

RECIPE_TEXT = """One-Pound Banana Cake
1 lb (453g) EACH: plain flour, unsalted butter, caster sugar, eggs (about 8), very ripe bananas.
Heat oven 175°C/350°F. Grease and line a 9-inch round tin.
Cream butter and sugar 4 min till pale and fluffy. Add eggs one at a time. Mash bananas to a thick pulp and stir in. Fold in flour in 3 parts, just till no streaks remain.
Bake 55-60 min till a skewer comes out clean, the top springs back, and edges pull from the tin. Cool 15 min in the tin.
Crumb: tight, buttery, damp. Aroma: caramelised banana and warm butter. Taste: deep banana, edges almost toffee.
Variations: (1) Brown-butter + toasted pecans folded in. (2) Espresso-cocoa: 2 tbsp cocoa + 1 shot espresso, swirled.
Tips: (1) Black-spotted bananas = moist crumb, starch turned to sugar. (2) Room-temp eggs = even rise, batter won't curdle. (3) Mash, never blend, bananas = flavour stays chunky and real."""


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(RECIPE_TEXT)
    except OSError as err:
        print("failed to write entry: %s" % err)
        raise


if __name__ == "__main__":
    main()
