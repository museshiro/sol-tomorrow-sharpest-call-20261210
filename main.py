#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single exact SOL/USD price call for Thursday 10 December 2026,
plus its single catalyst, to /output/entry.txt.

Grounding (9 Dec 2026, ~16:09 UTC): SOL trades at $62.57, up +6.5% in
24 hours, rebounding from a $52.30 low on 5 December. The call rides the
rally: a reported cluster of short liquidations sits near $65 (Crypto.news,
7 Dec), and the liquidation map shows further short stops stacked up to
$68.50 — once $65 trips, the forced buy-backs cascade into that next
pocket of stops.

No network access; the call is baked into this file.
"""

import os

ENTRY = (
    "SOL taps $68.50 on 10 December as the $65 liquidation cluster "
    "detonates: shorts who faded the +6.5% rally buy back in a cascade."
)


def main() -> int:
    # The gate requires 1-160 UTF-8 characters, not whitespace only.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be whitespace only"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Best-effort mirror next to the program; a read-only working
    # directory must never stop the entry from being written.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
