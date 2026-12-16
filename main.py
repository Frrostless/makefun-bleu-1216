"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Premise cluster: citrus-mint top spray, champion version. The
pyramid is explicit and the weights sum cleanly: 3.0 g of oils in
17.0 g of alcohol for a 20 g spray at 15%, every note at a
measurable 0.2 g or more, base weighed first and the bright top
added last, ten days of maceration, and a specific patch test.
"""

import os

ENTRY = (
    "Bright Blue, 20 g spray (15% oils): lemon 0.7 g, grapefruit "
    "0.6 g, mint 0.2 g, ginger 0.3 g, cedarwood 0.6 g, sandalwood "
    "0.4 g, incense 0.2 g, perfumer's alcohol 17.0 g. 1) Weigh the "
    "oils into a clean glass jar on a kitchen scale, base notes "
    "first: cedarwood, sandalwood, incense. 2) Add ginger, then "
    "lemon, grapefruit and mint. 3) Add the alcohol slowly, cap, "
    "and shake until clear. 4) Macerate 10 days in a cool dark "
    "cupboard, shaking daily; strain only if cloudy. 5) Bottle in "
    "a dark spray bottle and label the date. Safety: dab a little "
    "on the inner arm, wait 24 hours before wearing, keep sprayed "
    "skin out of strong sun, and stop if red or itchy."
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
