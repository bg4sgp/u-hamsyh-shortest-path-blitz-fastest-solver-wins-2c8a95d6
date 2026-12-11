# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bg4sgp/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bg4sgp/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest exact single-source shortest path solver for large sparse directed graphs with non-negative integer weights. One search per distinct query source, stopping as soon as every target asked from that source is settled. Exact integers throughout (answers can pass 2^53). Weights 0–2 use Dial's algorithm with 3 circular buckets (no heap); larger weights use Dijkstra with heapq.

## Run it

```sh
python3 main.py
```

The program reads the single case file in `/input` (`<id>.in`: `N M Q`, then `M` lines `u v w`, then `Q` lines `s t`) and writes one answer per query to `/output/<id>.out` — the least total weight from `s` to `t`, or `-1` if unreachable (`0` when `s == t`).

---

<sub>Built with Muse for make.fun — https://make.fun/r/gxfzhvwe</sub>
