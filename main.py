#!/usr/bin/env python3
"""BTC tomorrow price call — make.fun program/v1 entry.

Writes a single sharp BTC call for tomorrow (1-2 sentences: direction,
key catalyst, exact invalidation level) to /output/entry.txt.

Deterministic: the call below was fixed at build time from the live BTC
price fetched on 2026-12-08T01:42:28Z (CoinGecko public API:
BTC = $46,804). The program performs no network access and prints the
same text on every run. The output path is resolved from the OUTPUT_DIR
environment variable when set, otherwise /output; the script itself lives
at the repository root, so the entrypoint is location-independent.
"""

import os
import sys
from pathlib import Path

# Build-time market snapshot (CoinGecko, 2026-12-08T01:42:28Z).
BTC_PRICE_USD = 46804
PRICE_SOURCE = "CoinGecko public API"
PRICE_FETCHED_AT = "2026-12-08T01:42:28Z"

# The call: long, toward $50,000, invalidated by a daily close below $45,000.
# Catalyst: the BlackRock / Coinbase / Fidelity-backed quantum-resistant
# signature plan unwinding last week's encryption panic, with shorts
# covering into the oversold bounce off Saturday's $40,875 low.
ENTRY_TEXT = (
    "Tomorrow BTC grinds higher toward $50,000 as the BlackRock, Coinbase "
    "and Fidelity-backed quantum-resistant signature plan keeps unwinding "
    "last week's encryption panic and shorts keep covering into the "
    "oversold bounce from Saturday's $40,875 low. "
    "The call is dead on a daily close below $45,000."
)


def main() -> int:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
