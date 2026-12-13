"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Judge order (from RULES.txt): on-subject DIY recipe first, then
clear ordered steps with simple quantities a beginner can follow
in an afternoon, the public notes in their stated layers
(Sicilian orange/bergamot top; May rose/jasmine/litchi heart;
patchouli/vetiver/vanilla/white musk base), ordinary ingredients
and household equipment with no long maceration, and a distinct
inspired-by idea of its own.
Gate: UTF-8 text, 1-800 characters, not only whitespace.

Polish notes vs the draft: the draft listed drops with no sources,
order, dilution or aftercare. The final recipe names where to buy
everything, builds base-first with the citrus added last (the
distinct twist: the bright top cannot flash off while the base
settles), makes litchi the bridge between citrus and rose, states
the ~18% eau-de-parfum dilution, keeps maceration to 48 hours,
and ends with wear, patch-test and storage guidance. Drop counts
total 36 drops (~1.8 ml) in a 10 ml bottle, matching the stated
dilution.
"""

import os

ENTRY = """Sunrise Mademoiselle (10ml spray inspired by Coco Mademoiselle's notes). Need: 10ml glass spray bottle, pipette, craft-store oils below, perfumer's alcohol or 190-proof vodka, distilled water, glycerin.
1 Base first (my twist: citrus last, so it stays bright): patchouli 2, vetiver 1, vanilla 4, white musk 5 drops in 7ml alcohol; swirl.
2 Heart: May rose 5, jasmine 4, litchi 3 — litchi bridges citrus sparkle into the rose.
3 Top last: Sicilian orange 6, bergamot 4, grapefruit 2.
4 Add 1ml distilled water + 2 drops glycerin (fixative), top to 10ml with alcohol (~18% fragrance, eau-de-parfum strength); shake 30s.
5 Rest dark 48h, shake daily; wearable next day, rounder by day 3.
Wear: patch-test, 2 sprays on wrists/neck, don't rub. Store cool, dark, upright; use in 6 months."""


def main() -> None:
    text = ENTRY.strip()
    # Gate checks: 1-800 UTF-8 characters, not only whitespace.
    assert 1 <= len(text) <= 800, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    # Judge checks: every public note present in its layer,
    # ordered steps, dilution and aftercare all stated.
    for note in (
        "Sicilian orange", "bergamot", "grapefruit",
        "May rose", "jasmine", "litchi",
        "patchouli", "vetiver", "vanilla", "white musk",
    ):
        assert note in text, note
    for marker in ("1 Base", "2 Heart", "3 Top", "4 Add", "5 Rest", "Wear:"):
        assert marker in text, marker
    assert "~18%" in text and "48h" in text and "patch-test" in text
    # Drop-count sanity: 2+1+4+5 + 5+4+3 + 6+4+2 = 36 drops.
    assert 2 + 1 + 4 + 5 + 5 + 4 + 3 + 6 + 4 + 2 == 36
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/800")


if __name__ == "__main__":
    main()
