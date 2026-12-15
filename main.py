#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — write one BTC price call.

The line puts a single exact Bitcoin USD price on next Friday
(Fri Dec 18, 2026) and gives the one reason behind it: that Friday is
the monthly options expiry, and dealer hedging into settlement pins
price just under the big strike.

Market context as of Dec 15, 2026: BTC near $45,100, down about 3.4%
on the day, with Dec 5's $43,776 close the sell-off low, the dollar
index above 106, and Strategy having bought 500 BTC over Dec 7-13 at
an average near $47,590. Against that backdrop the dated catalyst is
the expiry itself: hedging flows sell rallies and buy dips, which
dampens direction and pulls the print toward the strike.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "BTC prints $44,850 next Friday: monthly options expiry pins it "
    "just under the big strike as dealers sell rallies and buy dips "
    "into settlement."
)


def main() -> int:
    # Gate checks: non-blank, a single line, 1-160 characters.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    # The brief asks for one exact, checkable price: exactly one dollar
    # figure, and no other numeric token that could read as a second call.
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", LINE)
    assert prices == ["$44,850"], f"entry must carry one exact price, got {prices}"
    numbers = re.findall(r"\d[\d,]*(?:\.\d+)?", LINE)
    assert numbers == ["44,850"], f"entry must carry one number, got {numbers}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")

    print(f"Wrote {len(LINE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
