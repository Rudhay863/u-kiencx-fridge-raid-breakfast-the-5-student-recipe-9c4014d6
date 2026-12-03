#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes one complete 10-minute,
high-protein student breakfast recipe to /output/entry.txt."""

RECIPE = """The 9am Lecture Survival Scramble

Ingredients (1 serving):
- 2 eggs
- 30 g oats
- 100 g Greek yogurt
- 1 slice bread
- 1 handful frozen mixed veg (about 80 g)
- 1 tsp oil, salt, pepper, chilli flakes

Steps:
1. Heat the oil in one pan over medium heat; tip in the frozen veg and cook 2 minutes.
2. Beat the eggs with a pinch of salt and pepper, then pour over the veg.
3. Stir gently for 2 minutes until just set, then fold in the oats — they drink up the egg and turn the scramble thick and golden — and cook 1 minute more.
4. Toast the bread while the eggs finish.
5. Pile the scramble on the toast, crown it with a cold dollop of yogurt and a pinch of chilli flakes. Hot, creamy, crunchy: breakfast that actually wakes you up.

Protein: about 28 g per serving — enough to survive the 9am lecture."""


def main():
    import os

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {out_path}")


if __name__ == "__main__":
    main()
