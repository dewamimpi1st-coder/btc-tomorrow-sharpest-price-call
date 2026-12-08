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

CALL_SENTENCE_1 = (
    "Tomorrow BTC pushes through $50,000 as the Fed's December 9 rate decision "
    "lands with the expected 25bp move already priced in, extending the relief "
    "rally off Saturday's $40,844 low."
)
CALL_SENTENCE_2 = "The call is dead on a daily close below $45,000."

# The call is assembled from its two sentences so each half is separately
# auditable; the join is whitespace-normalised before writing, so the
# written text is byte-identical to the researched call below.
CALL = " ".join((CALL_SENTENCE_1, CALL_SENTENCE_2))

# Named gates for the output contract: the bounty requires one committed
# direction, one named 24-hour catalyst and one exact invalidation level.
MIN_CALL_CHARS = 1
MAX_CALL_CHARS = 400
EXPECTED_SENTENCES = 2
REQUIRED_MARKERS = ("$50,000", "$45,000", "$40,844", "December 9")


def validate_call(text: str) -> None:
    """Fail loudly if the call breaks any part of the output contract."""
    if not MIN_CALL_CHARS <= len(text) <= MAX_CALL_CHARS:
        raise SystemExit(
            f"call must be {MIN_CALL_CHARS}-{MAX_CALL_CHARS} chars, "
            f"got {len(text)}"
        )
    if text != " ".join(text.split()):
        raise SystemExit("call must be single-spaced with no leading/trailing space")
    if text.count(".") != EXPECTED_SENTENCES:
        raise SystemExit(
            f"call must be exactly {EXPECTED_SENTENCES} sentences"
        )
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise SystemExit(f"call is missing required marker {marker!r}")
    if not text.endswith("."):
        raise SystemExit("call must end with a full stop")


def main() -> None:
    text = " ".join(CALL.split())
    validate_call(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Read-back check: what landed on disk must be the validated call,
    # byte for byte, before the run is allowed to report success.
    if out_path.read_text(encoding="utf-8") != text:
        raise SystemExit("read-back mismatch: entry.txt differs from validated call")
    print(text)
    print(f"chars={len(text)}")


if __name__ == "__main__":
    main()
