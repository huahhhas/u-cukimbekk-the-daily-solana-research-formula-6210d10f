#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun bounty entry.

Writes the daily Solana research + alerting workflow formula to
/output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt when set, for local tests).
Standard library only; no network access.
"""

import os

ENTRY = (
    "DAILY SOL FORMULA \u2014 07:00 UTC cron. 1) Pull Birdeye price+24h vol, "
    "Helius RPC on-chain (DEX swaps, whale wallets, new mints), LunarCrush "
    "sentiment. 2) Score 0\u201310: vol >$1M +2, whale inflow >$50K +3, sentiment "
    "swing >20% +2, 2+ sources agree +3; act only \u22657. 3) GPT-5 ranks top 5 "
    "with reasons, drops tokens with <3 sources. 4) Telegram alert "
    "instantly at \u22657; 4h cooldown per token; 18:00 UTC digest; dedupe by "
    "signal hash. 5) Guardrails: 10s Helius cache, retry \u00d73 with "
    "backoff, skip missing data, log runs, page on 2 missed runs. Quiet "
    "day: thresholds halved; wild day: recheck 15m, alert at \u22658."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
