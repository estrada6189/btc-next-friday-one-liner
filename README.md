# Bitcoin Next Friday: One Number, One Reason

[![make.fun bounty](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=badge&utm_campaign=btc-next-friday-one-liner)
[![rank](https://make.fun/badge/estrada6189/btc-next-friday-one-liner/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=btc-next-friday-one-liner)
[![reward](https://make.fun/badge/estrada6189/btc-next-friday-one-liner/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=btc-next-friday-one-liner)

One sharp line: a single exact Bitcoin USD price for next Friday (Fri Dec 18, 2026), and the one reason behind it.

> BTC prints $44,850 next Friday: monthly options expiry pins it just under the big strike as dealers sell rallies and buy dips into settlement.

**Verified character count:** 142 characters (gate: UTF-8, 1–160 characters, single line).

## The call

$44,850, pinned just under the big strike into Friday's monthly options expiry. That Friday is the third Friday of the month — the dated catalyst. As expiry approaches, options dealers hedge their strike exposure by selling into rallies and buying dips, and those hedging flows dampen directional moves and pull the settlement print toward the strike. With BTC near $45,100 on Dec 15, down about 3.4% on the day, a print just under the strike fits both the pin and the day's soft tone.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. Before
writing, it asserts the line is non-blank, a single line, and 1–160
characters long, matching the bounty gate.

```bash
python3 main.py
# or, to write somewhere else:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Why this line

- **One exact, checkable number:** $44,850 — a single dollar figure a reader can check against Friday's print, not a range, direction, or percentage.
- **One concrete, dated reason:** monthly options expiry pinning. It is specific to this Friday, not a generic mood that could be pasted onto any week.
- **A mechanism a trader can picture:** dealers selling rallies and buying dips to stay hedged into settlement — positioning flows, stated in plain English.
- **Signal over hype:** no shilling, no promised gains, no hedging in two directions — one price, one reason, one idea.
- **Grounded in the Dec 15 tape:** BTC near $45,100 after a down day, Dec 5's $43,776 close as the sell-off low, the dollar index above 106, and Strategy's 500 BTC bought Dec 7–13 near $47,590 overhead. The pin sits between spot and the low, where expiry gravity is strongest.
