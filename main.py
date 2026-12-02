#!/usr/bin/env python3
"""Write the upgraded fried-rice recipe to /output/entry.txt."""
from pathlib import Path

LINES = [
    "BROWN-BUTTER MISO FRIED RICE (serves 2)",
    "Rice: 3 cups cold day-old jasmine rice. Sauce: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp white miso, 1 tsp oyster sauce, 1 tsp sesame oil, 1/2 tsp sugar, white pepper. Protein: 150g chicken thigh. Veg: 100g peas and carrot, 80g sweetcorn. Egg: 2, beaten. Aromatics: 4 garlic, 3 spring onions, 1 tsp ginger, 1 chilli, 1 tbsp chilli crisp.",
    "1. High heat 1 min; oil in, fry chicken 3 min, remove. 2. Melt 1 tbsp butter; fry garlic, ginger, chilli 30 sec. 3. Egg in, scramble 20 sec, push aside. 4. Rice in, press flat, leave 1 min to char, toss. 5. Sauce round the wok edge, not on rice; toss 2 min. 6. Fold in chicken, veg, corn, onions; toss 1 min. Rest 1 min.",
    "Variations: (1) Kimchi: swap kecap for 2 tbsp kimchi, 1 tsp gochujang. (2) Prawn-pineapple: prawns for chicken, 100g pineapple, cashews.",
    "Tips: (1) Day-old rice only; warm rice clumps. (2) Hottest wok, press rice still for smoky char. (3) Sauce on the wok edge caramelises, never soaks grains.",
]

TEXT = "\n".join(LINES) + "\n"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
