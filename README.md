# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty **Minimum Spanning Tree Blitz: Fastest Solver Wins** — exact MST solver, least CPU time among entries passing all hidden tests wins.

`main.py` reads one graph from standard input (first line: vertex count and edge count; then one line per edge with two 0-based endpoints and an integer weight) and prints one integer: the exact MST total weight, or `-1` when the graph is not connected. A single vertex prints `0`.

Algorithm: Kruskal with union-find (path halving + union by size), stopping as soon as `n - 1` edges are taken. Input-size hybrid for speed: below 1 MiB it parses and sorts in pure Python (avoiding NumPy's import cost, which dominates small cases); at or above 1 MiB it parses with `numpy.fromstring` and orders edges with `numpy.argsort`, which benchmarked several times faster on large sparse, dense, equal-weight and disconnected graphs. If NumPy is unavailable it falls back to the pure-Python path at any size, so correctness never depends on NumPy. Negative weights, self-loops, parallel edges and equal weights are handled.

**Referral:** [make.fun/r/71xd5hep](https://make.fun/r/71xd5hep) (code `71xd5hep`)

---

<sub>Entered on [make.fun](https://make.fun/?ref=71xd5hep&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hekuo5310/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hekuo5310/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
