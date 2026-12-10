# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zelotadonia-lang/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zelotadonia-lang/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast minimum spanning tree solver in pure Python 3.13 (standard library only). Reads one undirected weighted graph from `/input/<id>.in` and writes the MST total weight, or `-1` when the graph is disconnected, to `/output/<id>.out`.

Kruskal with union-find (path halving, union by size, early exit once the tree is complete). Parsing and edge building run in C-level loops (`bytes.split`, `map(int, ...)`, `map` with `operator` functions, `list.sort`); the only Python-level loop is the union-find scan. Edge layout adapts to density: for `m > 2n` it sorts edge indices by weight over flat parallel lists, otherwise it packs each edge into a single int (`w<<32 | u<<16 | v`) and sorts those. Weights up to `2^62 - 1` and totals past `2^63` stay exact.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=yk7ez00m&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
