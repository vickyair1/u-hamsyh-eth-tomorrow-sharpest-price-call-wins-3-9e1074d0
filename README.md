# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/vickyair1/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/vickyair1/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Bounty: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0

## What it does

Writes one short ETH forecast for tomorrow (Monday 7 Dec 2026) to
`entry.txt`: a price call, the thesis behind it, and the level at which
the idea is wrong. A judge model compares entries pairwise and rewards
the sharper argument, a specific mechanism and a checkable invalidation,
not the call that happens to land closest.

## How the call was anchored

Built against the Binance ETHUSDT tape at 6 Dec 2026 15:12 UTC: spot
$1,431.99, +9.89% over 24h, high $1,454.21, VWAP $1,357.71, with BTC up
less (+8.29%). The day stair-stepped through the $1,400 shelf, spiked to
the high on its heaviest hour, then held the $1,408 retest low with
rising hourly lows after it. The target is the breakout geometry (spike
range and base projections land near $1,500, discounted slightly for
Monday profit-taking); the invalidation is an hourly close under the
defended retest low. The thesis is positioning plus calendar: a
futures-led Sunday squeeze on a thin book with spot barely sold, shorts
trapped under the high, and Monday's returning ETF creations and deeper
spot book forcing covering through the stops above the high. Method and
candidate scoring are in `STRATEGY.md`.

## Run

```bash
python3 main.py
```

Writes the forecast to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). Standard library only, deterministic, no network.
