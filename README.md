# mst-blitz-fastest-python

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/coffteaaa03/mst-blitz-fastest-python/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/coffteaaa03/mst-blitz-fastest-python/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty **Minimum Spanning Tree Blitz: Fastest Solver Wins**: a fast Python 3.13 (standard library only) solver that reads a weighted undirected graph and writes the exact total weight of its minimum spanning tree, or `-1` when the graph is not connected.

`main.py` reads the graph from `/input/<id>.in` (the only file in `/input`) and writes one line — the exact MST total weight, or `-1` — to `/output/<id>.out`. It never reads stdin and never prints the answer. Weights are exact Python integers (up to 2^62 − 1 per edge, totals past 2^63), so nothing is ever rounded through float.

## Algorithm

Kruskal with a speed twist: edges are packed into single integers
`(weight << 32) | (u << 16) | v` and sorted as plain ints (C-speed sort, no
tuple comparisons), then scanned once with an iterative union-find (path
halving, union by size). It stops as soon as `n − 1` tree edges are taken.
Loops and repeated edges are handled naturally; a graph that never reaches
`n − 1` taken edges is disconnected and yields `-1`.

Timed locally (Python 3.12, wall time including interpreter start, best of 5):
about 115 ms on the practice test (17,600 vertices, 50,600 edges) and
120–218 ms on synthetic worst cases at the limits (dense, long chain, many
equal weights, star, 50,000 vertices / 100,000 edges) — comfortably under the
reference Kruskal's 230–320 ms per hidden test.

## Run it

```sh
python3 main.py
```

Self-contained: no network, no secrets, no files outside the repo.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
