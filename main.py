"""Fridge Raid Breakfast entrypoint: writes the chosen recipe to /output/entry.txt."""
import os

RECIPE = """Crispy Cheese Oat-Egg Skillet
Ingredients: 2 eggs, 40 g rolled oats, 30 g grated cheddar, 40 g frozen peas, 1 spring onion, 1 tsp oil, salt, a pinch of chilli flakes.
1. Beat the eggs with the oats and a pinch of salt; rest 1 minute so the oats soften.
2. Heat the oil in a pan on medium-high. Pour in the mix and scatter over the peas and cheddar.
3. Fry 2-3 minutes until the edges turn crisp and golden and the top just sets.
4. Fold in half, slide onto a plate, top with sliced spring onion and chilli flakes.
Protein: about 26 g per serving. Serves 1. Ready in 8 minutes, one pan."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
