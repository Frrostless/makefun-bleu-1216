"""A DIY perfume recipe in grams, inspired by Bleu de Chanel.

Final-window version: 100 g bottle at 18% oils, every note weighable,
labelled pyramid, 21-day maceration, a fix-it adjustment, safety close.
Weights sum to exactly 100.0 g: 18.0 g oils in 82.0 g alcohol.
"""

import os

ENTRY = (
    "Blue Hour, 100 g bottle, 18% oils, every note weighable: Top: "
    "bergamot 4.0 g, lemon 2.0 g, mint 1.0 g. Heart: ginger 3.0 g, "
    "nutmeg 1.0 g, jasmine 2.0 g. Base: cedarwood 3.0 g, sandalwood "
    "1.5 g, incense 0.5 g. Perfumer's alcohol 82.0 g. Total exactly "
    "100.0 g. 1) Weigh base, then heart, then top into a dark glass "
    "bottle. 2) Add alcohol, cap, shake 1 minute. 3) Macerate 21 "
    "days cool and dark, shake daily week one. 4) Chill 2 hours, "
    "filter if cloudy, decant, label date. 5) Two sprays last 6-8 "
    "hours; too sharp, add 0.5 g sandalwood, rest 3 days. Safety: "
    "patch-test 24 hours, avoid sun on sprayed skin 12 hours."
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
