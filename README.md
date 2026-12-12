# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/FOX0740/makefun-mst-blitz-1212/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/FOX0740/makefun-mst-blitz-1212/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum-spanning-tree solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): read one undirected weighted graph and write the total weight of its minimum spanning tree, or `-1` when the graph is not connected.

## How it works

`main.py` is a single-file Python 3 program using only the standard library:

- **Fast input:** the whole input file is read as bytes and parsed in one C-level `map(int, data.split())` pass.
- **Kruskal's algorithm:** edges are sorted by weight, then a union-find (iterative path halving, union by size) grows the tree, stopping as soon as `n - 1` edges are taken — so on dense graphs most edges are never examined after the sort.
- **Exact arithmetic:** weights go up to 2^62 − 1 and totals can pass 2^63, so everything is exact Python integer arithmetic. No floats anywhere, so no precision is lost on huge weights.
- **Edge cases handled:** loops and repeated edges (skipped / handled by the sort order), weight-0 edges, a single vertex (answer `0`), fewer than `n - 1` edges (answer `-1` without sorting), and disconnected graphs (answer `-1`).

The program reads the graph from the single file in the input directory (`MAKEFUN_INPUT_DIR`, falling back to `/input`) and writes one line to the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to `/output`).

## Local test

```sh
# one case, e.g. the practice test (needs the kit's examples/)
mkdir -p /tmp/mst-in /tmp/mst-out
cp kit/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-kit/examples/input/p1-practice.in /tmp/mst-in/
MAKEFUN_INPUT_DIR=/tmp/mst-in MAKEFUN_OUTPUT_DIR=/tmp/mst-out python3 main.py
cat /tmp/mst-out/p1-practice.out   # expected: 16852277187083699135348
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
