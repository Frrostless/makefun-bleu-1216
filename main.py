"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Premise cluster: woody-incense base. The heaviest base of the set
(cedarwood, sandalwood and incense together outweigh the citrus),
with ginger bridging top and base; two weeks of maceration lets the
incense settle instead of smoking over the lemon.
"""

import os

ENTRY = (
    "Incense Blue, 20 g spray (17% oils): lemon 0.4 g, grapefruit "
    "0.4 g, mint 0.2 g, ginger 0.4 g, cedarwood 0.8 g, sandalwood "
    "0.7 g, incense 0.5 g, perfumer's alcohol 16.6 g. 1) Weigh "
    "cedarwood, sandalwood and incense into a jar first. 2) Add "
    "ginger and stir with a clean spoon handle. 3) Add lemon, "
    "grapefruit and mint, then the alcohol. 4) Cap, shake 1 minute. "
    "5) Macerate 14 days away from light, shaking every other day, "
    "then bottle in dark glass. Safety: test a dab on the inner arm "
    "for 24 hours, keep sprayed skin out of strong sun, and stop if "
    "it itches or reddens."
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
