"""Christmas Day Bitcoin Call entry.

Writes the winning candidate (see candidates.md) to /output/entry.txt.
The text is 793 characters, inside the 800-character gate, and ends with
the Christmas Day 2026 price call.
"""

import os

ENTRY = (
    "BTC is $47,182 on Dec 7, rebounding after $52,853 (Dec 4) fell to "
    "$40,782 (Dec 5), two-thirds below Oct 2025's $126,000+ peak. This "
    "reads as capitulation: liquidations hit $3.62B Friday and $4.34B "
    "Saturday, 85.5% longs; 14-day RSI is 13.2; weekend funding stayed "
    "neutral, so crowded longs are flushed. Relief is capped by ETF "
    "selling: U.S. spot funds lost $715.6M on Dec 3 and $535.7M on Dec 4 "
    "(~$1.38B in December) though they still hold 1,242,632 BTC. Standard "
    "Chartered's cut to a $60,000 year-end target on quantum risk to ~2M "
    "exposed coins adds headlines, not a broken chain. Assume outflows "
    "slow after this week's Fed decision and $40,782 holds; three more "
    "$500M+ outflow days or a close below that low proves me wrong. "
    "Christmas Day 2026: $55,000, range $48,000-$62,000, 55% confidence."
)


def main() -> None:
    # Gate guard, added after verifying the draft at 793 characters:
    # fail loudly rather than submit an over-length or call-less text.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.endswith("55% confidence."), ENTRY[-40:]
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
