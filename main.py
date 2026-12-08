#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the daily Solana research workflow formula to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

# Entry text (1-600 characters, UTF-8).
ENTRY = "06:00 UTC: pull SOL/USD plus BTC dominance (Binance), Jupiter 24h volume, top-10 Solana DEX pairs by 24h change (Birdeye), and X sentiment (LunarCrush). Flag only moves over 8% with volume 2x the 7-day median. 06:15: check funding plus open interest (Coinalyze); ignore any signal without on-chain confirmation (Solscan active addresses up 5%). Alerts: one Telegram ping per token per day, deduped by mint, silenced after 3 quiet days. Sundays run the same loop; quiet days still count."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate range"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
