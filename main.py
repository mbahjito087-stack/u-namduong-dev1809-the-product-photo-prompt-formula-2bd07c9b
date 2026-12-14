#!/usr/bin/env python3
"""Write a reusable product-photo prompt formula plus one filled example."""

import os

# Revised: the draft ran 128 words / 813 chars, over both caps. Compressed
# with slash options and dropped repeated connectives, which freed room for
# two seller-critical locks the draft lacked -- "fills 80% of frame" and
# "no glare" -- plus an explicit reuse instruction, while keeping all five
# required slots (lighting, background, angle, lens, style) labelled.
TEXT = """TEMPLATE: Studio e-commerce photo of [PRODUCT+material+color], centered, fills 80% of frame, on [BACKGROUND: seamless color+surface], [LIGHTING: source+direction+shadow], [ANGLE: eye-level/45°/top-down], [LENS: mm+f-stop], [STYLE: mood]; crisp label, true colors, soft contact shadow, no glare, hands, props, text, watermark; square crop.
EXAMPLE: Studio e-commerce photo of amber glass serum dropper bottle, cream label, centered, fills 80% of frame, on seamless warm-beige backdrop, travertine slab, large softbox upper-left, gentle shadow right, 45° three-quarter angle, 85mm f/8, minimal premium skincare style; crisp label, true amber color, soft contact shadow, no glare, hands, props, text, watermark; square crop.
Reuse: swap only bracketed slots."""


def main() -> None:
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
