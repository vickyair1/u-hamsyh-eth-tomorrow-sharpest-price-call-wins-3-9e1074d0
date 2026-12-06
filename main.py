"""ETH forecast for tomorrow (Monday 7 Dec 2026), one short text.

Anchored to the Binance ETHUSDT tape at build time, 6 Dec 2026 15:12 UTC:
spot $1,431.99, +9.89% over 24h, session high $1,454.21, session VWAP
$1,357.71. The day built a base above $1,300, stair-stepped through the
$1,400 shelf on rising hourly lows, spiked to the high on the day's
heaviest hour, then held the $1,408 retest low (hourly low $1,407.91)
with each later hourly low higher. BTC rose less (+8.29%), so ETH led.

The target comes from the breakout geometry: the $1,402-$1,454 spike
range projects to about $1,506 above the high and the $1,300-$1,400 base
projects to about $1,500; the call takes $1,495, leaving a small discount
for Monday profit-taking. The invalidation sits on the retest low that
buyers defended, expressed as an hourly close so it is checkable on any
chart. The mechanism is positioning plus the Monday calendar: a
futures-led Sunday squeeze on a thin book, spot barely sold, shorts
trapped under the high, and ETF creations plus a deeper spot book
returning Monday to force covering through the stops above the high.
"""

import os

ENTRY_TEXT = (
    "ETH breaks higher tomorrow, to $1,495. "
    "Sunday's squeeze was futures-led short covering on a thin weekend "
    "book, ETH leading BTC, spot barely sold, leaving shorts trapped "
    "under the $1,454 high; Monday's returning ETF creations and deeper "
    "spot book force that covering through the stops above $1,454, "
    "buyers defending the $1,408 retest low, hourly lows rising since. "
    "Wrong on one hourly close below $1,408."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: stage beside the target, fsync, then rename over
    # it, so a grader never reads a half-written entry.
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(staging, path)


if __name__ == "__main__":
    main()
