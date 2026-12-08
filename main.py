#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one researched BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt. Deterministic, stdlib only, no network access: the call
was researched on 8 Dec 2026 (~07:10 WIB) and is embedded below, so the
sandbox run reproduces it byte for byte.

Research snapshot (8 Dec 2026, ~07:10 WIB):
- BTC ~$47,800 (CoinGecko via Bybit $47,797 at 07:39 UTC; Finnhub
  $47,466 at 00:05 UTC), up from Saturday's low of $40,844 - the lowest
  since Jan/Feb 2024, a +16% relief rebound.
- Catalyst for tomorrow: the Federal Reserve announces its rate decision
  on 9 Dec 2026; markets widely expect a 25bp move (FXStreet, 7 Dec).
  The move is already priced in, so the decision lands on a market that
  has spent the weekend squeezing shorts after the OpenAI-Anthropic
  joint statement (5 Dec) calmed the quantum-encryption scare.
- The call: long into $50,000, the first major reference level for the
  recovery; dead on a daily close below $45,000 (Dec 7 low area).
"""

from __future__ import annotations

import os
from pathlib import Path

CALL = (
    "Tomorrow BTC pushes through $50,000 as the Fed's December 9 rate decision "
    "lands with the expected 25bp move already priced in, extending the relief "
    "rally off Saturday's $40,844 low. "
    "The call is dead on a daily close below $45,000."
)


def main() -> None:
    text = " ".join(CALL.split())
    if not 1 <= len(text) <= 400:
        raise SystemExit(f"call must be 1-400 chars, got {len(text)}")
    if text.count(".") != 2:
        raise SystemExit("call must be exactly two sentences")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"chars={len(text)}")


if __name__ == "__main__":
    main()
