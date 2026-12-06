#!/usr/bin/env python3
"""Bitcoin Price Tomorrow — writes one exact BTC price and one reason.

The gate accepts UTF-8 text of 1 to 280 characters. The call targets the
Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07, the day after the
entry deadline.

Reference, verified live on 2026-12-06 ~00:10 UTC: BTC at $43,168
(Finnhub/Binance), down from a $58,935 close on Dec 2 — a slide of about
27% in four days, through $50,000, with the $42,000 intraday floor tested
on Dec 4 and again on Dec 6. Momentum is still one-directional and every
bounce off the floor has been weaker than the last, so the call sits one
notch under the floor rather than chasing capitulation: if the floor
cracks, the close lands near the call; if it holds one more day, the call
is still close.
"""

import os
from pathlib import Path

TEXT = (
    "$41,900. The slide that wiped out a quarter of Bitcoin's value this "
    "week has not slowed, and the floor that caught every dip is failing "
    "its last test, so tomorrow's close lands one notch lower."
)


def main() -> None:
    # One exact price, one sentence of reasoning, nothing else.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
