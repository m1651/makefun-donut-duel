#!/usr/bin/env python3
"""Donut Duel entry: writes a 1 kg high-protein donut recipe to /output/entry.txt.

Python standard library only. No network access, no file reads.

The recipe text is assembled from clearly named section constants and
guarded to the 1-1000 character entry limit before it is written.
"""

import os

TITLE = "1 KG HIGH-PROTEIN DONUTS (makes 12)\n"

INGREDIENTS = (
    "Ingredients: 1 kg high-protein flour, 12 g instant yeast, 110 g sugar, "
    "2 eggs (100 g), 500 ml warm milk (35 C), 70 g soft butter, 16 g salt.\n"
)

METHOD = (
    "Mix: Whisk flour, yeast, sugar and salt. Add eggs and milk; stir to a "
    "shaggy dough. Knead 8-10 min until smooth and elastic, then knead in "
    "the butter until fully absorbed and the dough passes the windowpane test.\n"
    "Proof: Cover and bulk-proof 60-90 min at 24-27 C until doubled. Punch "
    "down, roll to 1.5 cm thick, cut rings, rest 20 min.\n"
    "Fry: Heat oil to 175-180 C. Fry 60-90 s per side until deep golden. "
    "Drain on a wire rack, not paper.\n"
)

TOPPINGS = (
    "Glazes: (1) Vanilla: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. "
    "(2) Chocolate: 100 g dark chocolate + 40 g butter, melted together.\n"
)

TIPS = (
    "Tips: (1) Oil below 175 C makes greasy donuts, so keep a thermometer in "
    "the oil. (2) If the dough has not doubled, wait longer; under-proofed "
    "donuts stay dense. (3) Glaze while warm, store airtight, and reheat "
    "10 s in the microwave to stay soft."
)

RECIPE = "".join([TITLE, INGREDIENTS, METHOD, TOPPINGS, TIPS])


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(
            f"Entry text must be 1-1000 characters, got {len(RECIPE)}"
        )
    if not RECIPE.strip():
        raise ValueError("Entry text must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
