#!/usr/bin/env python3
"""Write a short inspired-by kitchen perfumery recipe to /output/entry.txt."""

import os

ENTRY = """Blue Hour, inspired-by (not the branded perfume) - 50.0g
Weigh essential oils on a 0.1g scale:
Top: lemon 1.6g, mint 0.4g. Heart: grapefruit 1.6g, ginger 0.7g.
Base: cedarwood 1.7g, sandalwood 1.5g, incense (frankincense) 0.5g.
Oils total 8.0g, plus 42.0g perfumer's alcohol (95% ethanol).
1. In a clean glass bottle add base, then heart, then top oils; swirl 30 seconds.
2. Pour in alcohol slowly, cap, shake gently 1 minute.
3. Macerate 14 days in a cool, dark cupboard, shaking daily the first week, then leave still.
4. Rest 2 days; if cloudy, coffee-filter into a spray bottle. Store capped away from heat and sun.
Patch test: dab one drop of the finished diluted perfume on the inner elbow, wait 24 hours, and do not use if red, itchy or burning. Keep from eyes and flames.
"""

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, len(text)
    # Gram weights must add up: oils 8.0g + alcohol 42.0g = 50.0g.
    oils = [1.6, 0.4, 1.6, 0.7, 1.7, 1.5, 0.5]
    assert abs(sum(oils) - 8.0) < 1e-9
    assert abs(sum(oils) + 42.0 - 50.0) < 1e-9
    for note in ("lemon", "grapefruit", "mint", "ginger",
                 "cedarwood", "sandalwood", "incense"):
        assert note in text.lower(), note
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} chars, oils 8.0g + alcohol 42.0g = 50.0g -> {path}]")

if __name__ == "__main__":
    main()
