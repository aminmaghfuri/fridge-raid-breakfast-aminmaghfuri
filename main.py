"""Cheesy Oat Pancakes with Yogurt (N7) — Fridge Raid Breakfast entry v2; writes the recipe to entry.txt."""

import os

ENTRY = """Cheesy Oat Pancakes with Yogurt
Ingredients: 2 eggs, 40 g rolled oats, 30 g grated cheddar, 100 g Greek yogurt, 1 tsp oil, salt, a pinch of chilli flakes.
1. Beat the eggs with the oats, half the yogurt and a pinch of salt; rest 1 minute so the oats soften.
2. Heat the oil in a pan on medium-high. Spoon in 3 small pancakes and scatter over the cheddar.
3. Fry 2 minutes a side until golden and crisp at the edges.
4. Stack on a plate, top with the rest of the yogurt and chilli flakes.
Protein: about 34 g per serving. Serves 1. Ready in 9 minutes, one pan."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
