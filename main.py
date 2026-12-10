#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call (Akun 1 / @joyboy1).

Writes one SOL price call (one sentence, 134 characters) to
/output/entry.txt: direction, one exact level for tomorrow (Dec 11),
one catalyst, and one invalidation level.

Context checked 2026-12-10: SOL ~$60.97 (CoinGecko), rebounding from the
$52.30 low of Dec 4 after the NSA post-quantum advisory selloff; the $65
zone holds the largest cluster of short liquidations, and a daily close
above $65 opens $68.70-$69.90. US CPI lands Thursday Dec 10, the day
before this call's target day, so a cool print is the trigger that
unwinds the short cluster into forced covering.
"""

import os

CALL = (
    "SOL closes above $65 tomorrow as a cool CPI print unwinds the $65 "
    "short cluster into forced covering, invalid if SOL closes below $60."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
