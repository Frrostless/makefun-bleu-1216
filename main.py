"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Premise cluster: citrus-mint top spray. The smallest, quickest
batch of the set: 10 g at 15% oils, base weighed first and the
bright citrus-mint top added last, wearable on day 3 and rounder
on day 7 so a beginner is not asked to wait weeks.
"""

import os

ENTRY = (
    "Blue Kitchen, 10 g spray (15% oils): lemon 0.3 g, grapefruit "
    "0.3 g, mint 0.1 g, ginger 0.2 g, cedarwood 0.3 g, sandalwood "
    "0.2 g, incense 0.1 g, perfumer's alcohol 8.5 g. 1) Put a small "
    "glass bottle on a 0.1 g kitchen scale and tare it. 2) Add the "
    "cedarwood, sandalwood and incense first, then ginger, then "
    "lemon, grapefruit and mint last so the bright notes stay fresh. "
    "3) Pour in the alcohol, cap and shake 30 seconds. 4) Rest in a "
    "dark cupboard 7 days, shaking once a day; it is wearable on day "
    "3, rounder on day 7. 5) Decant into a 10 ml spray bottle. "
    "Safety: patch-test one dab on the inner arm and wait 24 hours; "
    "skip sun on sprayed skin that day, and stop if it itches or "
    "reddens."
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
