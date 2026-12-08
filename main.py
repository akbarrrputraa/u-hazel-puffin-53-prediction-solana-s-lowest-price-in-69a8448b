#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

One line, one exact number: SOL's predicted lowest price over the next
24 hours, the concrete levels behind it, and the close that proves it
wrong. Python 3 standard library only, deterministic, no network calls.

Price anchor checked live at build time (2026-12-08 ~21:15 WIB):
SOL/USD spot about $60.01, 24h range $58.62-$62.20, down about 2.3% in
24h and about 17% in 7 days. Daily lows have climbed since the washout:
$53.02 (5 Dec), $56.49 (6 Dec), $58.94 (7 Dec), $58.68 (8 Dec) — the
$58.62 area has been defended twice while the low keeps rising.
"""

# --- Anchor (live spot and 24h range at build time) ---
ANCHOR_PRICE_USD = 60.01
ANCHOR_24H_LOW_USD = 58.62
ANCHOR_24H_HIGH_USD = 62.20
WASHOUT_LOW_USD = 53.02

# --- The call ---
# A roughly 3.6% dip from the anchor: deep enough to sweep the stops
# parked under the twice-defended $58.62 low, shallow enough that the
# rising daily-low bid absorbs it. Invalidation is a close under $57.50.
PREDICTED_LOW_USD = 57.84
INVALIDATION_CLOSE_USD = 57.50

ENTRY_TEXT = (
    "SOL's next-24h low: $57.84. From $60.01 it sweeps stops under "
    "twice-defended $58.62 into the higher-low bid ($53.02->$58.68); "
    "wrong only on a close below $57.50."
)


def build_entry() -> str:
    """Return the one-line call, held inside the 1-180 character gate."""
    # The call must stay internally consistent with its own anchor:
    # a sweep below the defended low, above the invalidation close.
    assert INVALIDATION_CLOSE_USD < PREDICTED_LOW_USD < ANCHOR_24H_LOW_USD
    assert ANCHOR_24H_LOW_USD < ANCHOR_PRICE_USD < ANCHOR_24H_HIGH_USD
    assert WASHOUT_LOW_USD < INVALIDATION_CLOSE_USD
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 180"
    assert "\n" not in text, "entry must be a single line"
    assert f"${PREDICTED_LOW_USD:.2f}" in text, "call must name its number"
    return text


def main() -> None:
    text = build_entry()
    print(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local run without the sandbox /output directory.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
