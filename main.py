#!/usr/bin/env python3
"""Deterministic DIY fragrance entry generator (stdlib only)."""
from decimal import Decimal
from pathlib import Path

TITLE = "Kitchen Perfumery: Dry Sandalwood, Inspired By"

# Concentrate formula, grams. Must total exactly 10.00 g.
INGREDIENTS = [
    ("sandalwood accord", Decimal("2.80")),
    ("cedarwood", Decimal("1.50")),
    ("ambroxan type amber", Decimal("1.20")),
    ("leather accord", Decimal("0.90")),
    ("iris/orris accord", Decimal("0.80")),
    ("clean musk", Decimal("0.80")),
    ("dry papyrus accord", Decimal("0.60")),
    ("cardamom", Decimal("0.50")),
    ("violet leaf accord", Decimal("0.40")),
    ("benzyl benzoate", Decimal("0.50")),
]

CONCENTRATE_TOTAL = Decimal("10.00")
USED_CONCENTRATE = Decimal("9.00")
ALCOHOL = Decimal("41.00")
BATCH_TOTAL = Decimal("50.00")
DILUTION_PERCENT = Decimal("18")


def build_entry() -> str:
    total = sum((grams for _, grams in INGREDIENTS), Decimal("0"))
    assert total == CONCENTRATE_TOTAL, f"concentrate sums to {total}, not 10.00"
    assert USED_CONCENTRATE + ALCOHOL == BATCH_TOTAL
    assert USED_CONCENTRATE / BATCH_TOTAL * 100 == DILUTION_PERCENT

    lines = [
        TITLE,
        "An original home blend in a dry sandalwood style, inspired by, not a branded copy.",
        "Concentrate, weigh in grams (10.00 g total):",
    ]
    lines += [f"{name} {grams:.2f} g" for name, grams in INGREDIENTS]
    lines += [
        "Method: tare scale, add heaviest first, stir 2 min, rest sealed 48 hours.",
        "Dilute 18%: 9.00 g concentrate + 41.00 g perfumer alcohol = 50.00 g.",
        "Macerate 14 days dark and cool, shake gently daily, then rest 2 days.",
        "Filter only if cloudy. Bottle, label date and allergens.",
        "Safety: check each supplier IFRA limit first. Patch test inner elbow, wait 24 h, stop if irritation. Avoid eyes, broken skin, flames; keep from children.",
        "Wear: 2 sprays, dry woods and leather first, soft iris musk later.",
    ]
    entry = "\n".join(lines) + "\n"
    encoded = entry.encode("utf-8")
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars"
    assert entry.encode("utf-8").decode("utf-8") == entry
    assert len(encoded) >= len(entry)
    return entry


def main() -> None:
    entry = build_entry()
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")
    try:
        root_out = Path("/output/entry.txt")
        root_out.parent.mkdir(parents=True, exist_ok=True)
        root_out.write_text(entry, encoding="utf-8")
    except OSError:
        pass
    print(entry, end="")
    print(f"chars={len(entry)}")


if __name__ == "__main__":
    main()
