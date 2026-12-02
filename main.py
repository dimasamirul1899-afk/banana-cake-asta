#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe (1 lb each of flour,
butter, sugar, eggs and very ripe bananas) to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no dependencies.
"""

import os

RECIPE = (
    "One Pound Banana Cake\n"
    "\n"
    "Beat 1 lb (454 g) butter with 1 lb (454 g) sugar until pale, about 4 minutes. "
    "Mash 1 lb (454 g) very ripe bananas, skins black, until smooth. "
    "Beat in 1 lb (454 g) eggs, about 8, a little at a time. "
    "Fold in 1 lb (454 g) self-raising flour, salt, then the bananas, until no dry streaks show.\n"
    "\n"
    "Pour into a greased, lined 9-inch round cake pan. "
    "Bake at 350°F (175°C) for 55–60 minutes, until golden, springy, and a skewer comes out clean. "
    "Cool 15 minutes, then turn out.\n"
    "\n"
    "Buttery, tender and damp, it smells of caramelised banana and vanilla; each bite tastes of deep, honeyed banana.\n"
    "\n"
    "Variations: add dark chocolate chips and cocoa for a marbled chocolate version; or use brown sugar and chopped walnuts for a toffee-nut crumb.\n"
    "\n"
    "Tips: use bananas so ripe they smell boozy; greener ones taste of nothing. "
    "Stop the moment the flour disappears, or the crumb turns tough. "
    "Bake mid-oven; don't open the door before 45 minutes, or the centre sinks."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
