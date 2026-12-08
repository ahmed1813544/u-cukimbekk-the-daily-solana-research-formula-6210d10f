#!/usr/bin/env python3
"""Daily Solana research formula entry.

Writes the formula text to /output/entry.txt (or the path in
ENTRY_OUTPUT / first CLI argument). Deterministic: same input,
same bytes, every run. Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Daily Solana research loop, runs 06:00 UTC via cron. "
    "1) Pull: CoinGecko SOL price + 24h volume, Helius RPC TPS and median fee, "
    "Birdeye DEX volume, Santiment social volume. "
    "2) Score: price move >5%, DEX volume >2x 7-day median, TPS <2,000, "
    "fee spike >3x median. "
    "3) Claude Sonnet reads the numbers + top 5 trending tokens and labels "
    "each move noise or signal. "
    "4) Alert only score >=7/10: Telegram + email, dedupe key per token, "
    "4h cooldown, max 3 alerts/day. "
    "5) Retry feeds 3x with backoff; missing feed logs + skips; "
    "2 missed runs page Discord. "
    "Quiet Sunday: same loop, thresholds -20%."
)


def main() -> int:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
