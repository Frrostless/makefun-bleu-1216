"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Premise cluster: woody-incense base. Cedarwood is the single
largest note in a 20 g batch at 16% oils; the citrus-mint top is
deliberately modest so the dry-down, not the opening, carries the
resemblance, and ten days of maceration is the compromise wait.
"""

import os

ENTRY = (
    "Cedar Blue, 20 g spray (16% oils): lemon 0.4 g, grapefruit "
    "0.4 g, mint 0.2 g, ginger 0.4 g, cedarwood 0.9 g, sandalwood "
    "0.6 g, incense 0.3 g, perfumer's alcohol 16.8 g. 1) Tare a jar "
    "on the scale and weigh in cedarwood, sandalwood and incense. "
    "2) Add ginger, then lemon, grapefruit and mint. 3) Pour in the "
    "alcohol, cap and shake until one clear liquid. 4) Rest 10 days "
    "away from light and heat, shaking daily. 5) Bottle in dark "
    "glass with the date on the label. Safety: test a dab on the "
    "inner arm, wait 24 hours before wearing, keep sprayed skin out "
    "of strong sun, and wash off if it stings."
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
