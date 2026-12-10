#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes the winning DIY recipe (candidate C01, 992 chars) to /output/entry.txt.
Deterministic, no network, no input.
"""
import os

ENTRY = ("Sauvage at home, 30 ml at 20% EDP. I weigh everything on a 0.01 g kitchen scale, because drops lie. "
         "Into an amber bottle: ambroxan 0.30 g, vanilla absolute 0.45 g, star anise oil 0.20 g, lavender 40/42 0.90 g, "
         "Sichuan pepper CO2 extract 0.35 g, Calabrian bergamot FCF 1.80 g - 4.00 g of concentrate. Warm the ambroxan in the "
         "bergamot until it clears, add base first, then heart, then top, and shake hard. Macerate 21 days in a dark cupboard, "
         "shaking daily. Dilute with 16.0 ml perfumer's alcohol to 20% EDP, rest 48 hours, chill and filter. Patch-test 24 hours "
         "on your inner arm first. Bergamot FCF is the phototoxicity-safe one, but the alcohol is flammable: mix by an open "
         "window, no flame anywhere near, and store the bottle cool and dark. Wear it and clock it: bergamot bright for 20 minutes, "
         "peppered lavender through the afternoon, ambroxan and vanilla still on the wrist at midnight. If the pepper shouts over "
         "the lavender, add 0.10 g lavender and rest 3 more days - never more pepper.")


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1-1000"
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: the file the grader reads must be exactly ENTRY.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
