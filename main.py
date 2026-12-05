#!/usr/bin/env python3
"""Dorm-Room Peanut Butter Banana Pancakes.

Writes a single one-pan, 10-minute student breakfast recipe to
<output>/entry.txt, where <output> comes from MAKEFUN_OUTPUT_DIR
(default /output). Stdlib only, fully deterministic.
"""

import os

TEXT = """Dorm-Room Peanut Butter Banana Pancakes

Warm, fluffy, and sweet enough to feel like dessert for breakfast, all from one pan in just 10 minutes.

Ingredients (1 serving):
- 1 ripe banana
- 1 egg
- 40 g rolled oats (about 4 tbsp)
- 2 tbsp peanut butter
- 100 g plain yogurt, for topping
- 1 tsp honey, optional
- A pinch of salt
- A little butter or 1 tsp oil, for the pan

Method:
1. Mash the banana in a bowl until almost smooth.
2. Beat in the egg, then stir in the oats, 1 tbsp of the peanut butter, and the salt. Rest for 2 minutes so the oats soften.
3. Melt the butter in a pan over medium heat. Spoon in 4 small pancakes and fry for 2 minutes per side until golden.
4. Stack them high and top with the yogurt, the remaining peanut butter, and a drizzle of honey.

Protein: roughly 24 g per serving, a rough estimate from the ingredients (egg ~6 g + oats ~5 g + peanut butter ~8 g + yogurt ~5 g). One pan, 10 minutes, breakfast done.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
