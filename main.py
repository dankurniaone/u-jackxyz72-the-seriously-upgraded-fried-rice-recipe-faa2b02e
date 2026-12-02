"""The Seriously Upgraded Fried Rice Recipe entry.

Writes one complete fried rice recipe to /output/entry.txt and checks
it against the gate before finishing: UTF-8 text, 1 to 1000 chars.

The recipe is baked into this file, so the program needs no network
and no third-party packages at grade time.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.txt")

MAX_CHARS = 1000

RECIPE = """SALTED-EGG SAMBAL FRIED RICE (1 serving, 12 min)
Rice: 300g cold day-old jasmine rice.
Sauce: 15ml kecap manis, 10ml light soy, 5ml fish sauce, 5g sugar.
Protein: 2 salted egg yolks (30g), mashed; 80g prawns.
Veg: 60g long beans, 1cm pieces; 40g shallots, sliced.
Egg: 1 egg, beaten, pinch of salt.
Aromatics: 3 garlic cloves, minced; 15g sambal; 10g ginger, grated.
Heat 15ml oil in a wok on high until smoking, 30s. Fry garlic, ginger, sambal 20s. Add prawns, 90s until pink. Push aside; scramble egg 30s. Add rice, press flat, leave 60s untouched to crisp, then toss. Add sauce, toss 60s. Fold in yolk and beans, toss 60s until every grain is gold. Squeeze in half a lime, the acid lifts the rich sauce. Top with shallots.
Variations: 100g diced chicken thigh instead of prawns; 10g gochujang instead of sambal.
Tips: cold rice only, warm rice glues into a lump. Keep the wok smoking hot or the rice steams soggy. Leave the rice alone a full minute, that untouched minute makes the smoky crust.
"""


def main():
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate fail: entry is {len(text)} chars, must be 1-1000")
    text.encode("utf-8")
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {DEST} ({len(text)} chars)")


if __name__ == "__main__":
    main()
