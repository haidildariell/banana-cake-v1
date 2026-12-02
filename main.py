"""One Pound, One Perfect Banana Cake.

Writes the winning banana cake recipe to entry.txt.
Standard library only.
"""

import os
from pathlib import Path

RECIPE_LINES = [
    "One-Pound Banana Cake",
    "1 lb (453g) EACH: plain flour, unsalted butter, caster sugar, eggs (about 8), very ripe bananas.",
    "Heat oven 175°C/350°F. Grease and line a 9-inch round tin.",
    "Cream butter and sugar 4 min till pale and fluffy. Add eggs one at a time. Mash bananas to a thick pulp and stir in. Fold in flour in 3 parts, just till no streaks remain.",
    "Bake 55-60 min till a skewer comes out clean, the top springs back, and edges pull from the tin. Cool 15 min in the tin.",
    "Crumb: tight, buttery, damp. Aroma: caramelised banana and warm butter. Taste: deep banana, edges almost toffee.",
    "Variations: (1) Brown-butter + toasted pecans folded in. (2) Espresso-cocoa: 2 tbsp cocoa + 1 shot espresso, swirled.",
    "Tips: (1) Black-spotted bananas = moist crumb, starch turned to sugar. (2) Room-temp eggs = even rise, batter won't curdle. (3) Mash, never blend, bananas = flavour stays chunky and real.",
]


def build_entry():
    """Join the recipe lines into the exact entry text."""
    return "\n".join(RECIPE_LINES)


def resolve_entry_path(output_dir):
    """Resolve the entry.txt path, creating the output directory if needed."""
    target_dir = Path(output_dir)
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    return target_dir / "entry.txt"


def write_text_file(path, text):
    """Write text to the given path as UTF-8."""
    Path(path).write_text(text, encoding="utf-8")
    return Path(path)


def save_entry(text, output_dir):
    """Write text to entry.txt inside output_dir via the path helpers."""
    target = resolve_entry_path(output_dir)
    return write_text_file(target, text)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    text = build_entry()
    target = resolve_entry_path(output_dir)
    write_text_file(target, text)


if __name__ == "__main__":
    main()
