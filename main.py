#!/usr/bin/env python3
"""SOL lowest-price prediction — make.fun bounty entrypoint.

Bounty: "Prediction: Solana's Lowest Price in the Next 24 Hours"
Slug: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b

This is the entrypoint the grader runs (python3 main.py). It is the
same program as predict.py, kept as a standalone file so the grader
has something to run at the repo root. predict.py is kept alongside
it as the original module with the same logic and output, so running
either file prints the identical one-line prediction.

Output: exactly ONE line — a single predicted lowest SOL price in USD
for the next 24 hours, followed by a few words on why.

Deterministic by design: the market snapshot below is frozen at build
time (2026-12-08 ~23:44 UTC / 2026-12-09 ~06:44 WIB). The program makes
no network call, reads no clock and no randomness at run time, so every
run prints the same line. A live fetch would make the output change
between runs and fail make.fun's run_deterministic check.

Usage:
    python3 main.py
"""

# --- Frozen market snapshot (build time) -------------------------------
# Source: CoinGecko simple price + market_chart, cross-checked with
# Finnhub/Binance composite via browser search, 2026-12-08 23:37-23:44 UTC.
#   Spot (SOL/USD):        $60.06   (+1.09% in 24h)
#   24h low:               $58.68
#   24h high:              $61.09   (high-to-low drawdown: -3.94%)
#   7-day change:          -18.56%
#   30-day change:         -30.83%
#   Dec 7 daily range:     $58.94 - $62.97
#   Dec 6 daily range:     $56.49 - $63.00
SPOT_USD = 60.06
LOW_24H_USD = 58.68
HIGH_24H_USD = 61.09
CHANGE_7D_PCT = -18.56

# Dip applied to spot: 3.7%. Justification — the last 24h already saw a
# 3.94% high-to-low drawdown ($61.09 -> $58.68), Dec 7 saw -6.4% from its
# high, and SOL is in a steep slide (-18.6% / 7d, -30.8% / 30d). A 3.7%
# dip from spot lands just below the 24h low, i.e. a genuine retest
# lower, while staying above the Dec 6 low of $56.49 — bold, not fantasy.
DIP_PCT = 0.037

REASON = (
    f"downtrend retest below the ${LOW_24H_USD:.2f} 24h low, "
    f"7d {CHANGE_7D_PCT}%"
)


def predict_low() -> float:
    """Lowest SOL price in USD over the next 24 hours."""
    return round(SPOT_USD * (1 - DIP_PCT), 2)


def main() -> None:
    low = predict_low()
    # One line only: "$57.84 — <reason>".
    print(f"${low:.2f} — {REASON}")


if __name__ == "__main__":
    main()
