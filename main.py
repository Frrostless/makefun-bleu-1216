"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Premise cluster: ginger spice heart. Ginger outweighs every other
single note, giving the warm spiced centre the brief's pyramid
asks for, while the citrus top and woody base stay in proportion
and the total still sums to a plain 20 g at 15% oils.
"""

import os

ENTRY = (
    "Spiced Blue, 20 g spray (15% oils): lemon 0.5 g, grapefruit "
    "0.5 g, mint 0.2 g, ginger 0.7 g, cedarwood 0.6 g, sandalwood "
    "0.3 g, incense 0.2 g, perfumer's alcohol 17.0 g. 1) Tare a jar "
    "on the scale; weigh in cedarwood, sandalwood and incense. "
    "2) Add ginger and swirl well. 3) Add lemon, grapefruit and "
    "mint, then pour in the alcohol. 4) Cap and shake until clear. "
    "5) Rest 10 days in a cool dark cupboard, shaking once a day. "
    "6) Bottle in dark glass and date the label. Safety: dab on the "
    "inner arm, wait 24 hours before wearing, keep citrus-sprayed "
    "skin out of midday sun, and wash off if irritation starts."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
