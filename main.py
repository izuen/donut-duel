#!/usr/bin/env python3
"""Donut Duel entry: a complete, cookable brown-butter maple-glazed donut recipe.

Writes the recipe to /output/entry.txt (1-1000 chars, UTF-8).
"""

import os

ENTRY = """Brown-Butter Maple-Glazed Donuts -- makes 12
Dough: 500g bread flour, 10g instant yeast, 60g sugar, 8g salt, 2 eggs, 180ml warm whole milk (38C), 60g soft butter, 1 tsp vanilla extract.
1. Whisk flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 minutes until smooth, then knead in the butter for 3 minutes.
2. Cover and rise 60 minutes at 24C until doubled in size.
3. Roll to 1.5cm thick; cut 12 rings with an 8cm cutter and a 3cm hole. Rest 30 minutes until puffy.
4. Fry in oil at 175C, 60-75 seconds per side, until deep golden. Drain 2 minutes on a rack.
Glaze: 120g icing sugar, 3 tbsp maple syrup, 2 tbsp brown butter, 1 tbsp milk, a pinch of salt. Whisk until smooth; dip the warm donuts, then let set 10 minutes before serving."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
