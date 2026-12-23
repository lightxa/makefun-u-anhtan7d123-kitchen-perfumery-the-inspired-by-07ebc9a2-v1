#!/usr/bin/env python3
"""Deterministic entry writer: DIY fragrance inspired by Santal 33.

Stdlib only. Builds the formula from weighed parts, checks that the
grams and the dilution add up, validates the 1..1000 character gate,
and writes the entry text to output/entry.txt (and /output/entry.txt
when that directory is writable).
"""
from pathlib import Path

# Concentrate, grams as supplied (neat oils/absolutes/aromachemicals).
TOP = [
    ("cardamom EO", 0.35),
    ("linalool", 0.45),
    ("violet leaf abs.", 0.05),
]
HEART = [
    ("Hedione", 0.85),
    ("Iso E Super", 1.70),
    ("orris butter", 0.15),
    ("cypriol EO", 0.15),
]
BASE = [
    ("sandalwood EO", 2.75),
    ("Javanol", 0.55),
    ("Virginia cedar EO", 1.35),
    ("ambroxan", 0.45),
    ("ethylene brassylate", 0.85),
    ("labdanum abs.", 0.30),
    ("rectified birch tar", 0.05),
]

CONCENTRATE_G = 10.00
DILUTION = 0.18  # 18% w/w finished spray
FINISHED_G = 10.00


def fmt(parts):
    return ", ".join(f"{name} {grams:.2f}" for name, grams in parts)


def build_entry():
    top_g = round(sum(g for _, g in TOP), 2)
    heart_g = round(sum(g for _, g in HEART), 2)
    base_g = round(sum(g for _, g in BASE), 2)
    total = round(top_g + heart_g + base_g, 2)
    assert total == CONCENTRATE_G, total
    concentrate_used = round(FINISHED_G * DILUTION, 2)
    alcohol_g = round(FINISHED_G - concentrate_used, 2)
    assert concentrate_used == 1.80 and alcohol_g == 8.20

    lines = [
        "Kitchen Santal, inspired by Santal 33 (not the branded product)",
        f"Concentrate {CONCENTRATE_G:.2f} g, weighed to 0.01 g:",
        f"Top ({top_g:.2f} g): {fmt(TOP)}.",
        f"Heart ({heart_g:.2f} g): {fmt(HEART)}.",
        f"Base ({base_g:.2f} g): {fmt(BASE)}.",
        "Sandalwood/Javanol lead; cedar/Iso E dry it; cardamom/violet "
        "lift; orris softens; cypriol/labdanum/birch trace: smoke/leather.",
        "Mix base, heart, top in amber vial; stir till solids dissolve "
        "(warm bath if needed). Rest 7 days dark.",
        f"Dilute 18% w/w: {concentrate_used:.2f} g concentrate + "
        f"{alcohol_g:.2f} g perfumer's alcohol (95% ethanol) = "
        f"{FINISHED_G:.2f} g. Macerate 3-4 weeks dark, shake daily week "
        "1, rest, decant to spray vial.",
        "Safety: obey supplier SDS/IFRA leave-on limits (lowest governs). "
        "Patch-test diluted spray on inner forearm 24-48 h; stop if "
        "red/itchy. Avoid eyes, broken skin, children, flame.",
    ]
    return "\n".join(lines) + "\n"


def validate(text):
    assert text.strip(), "entry is only white space"
    assert 1 <= len(text) <= 1000, f"gate length failed: {len(text)}"
    text.encode("utf-8")
    for needle in ("Top (", "Heart (", "Base (", "18%", "Macerate",
                   "Patch-test", "inspired by Santal 33"):
        assert needle in text, f"missing: {needle}"


def main():
    entry = build_entry()
    validate(entry)
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(entry, encoding="utf-8")
    try:
        root_out = Path("/output")
        root_out.mkdir(parents=True, exist_ok=True)
        (root_out / "entry.txt").write_text(entry, encoding="utf-8")
    except OSError:
        pass
    print(entry, end="")
    print(f"[{len(entry)} characters]")


if __name__ == "__main__":
    main()
