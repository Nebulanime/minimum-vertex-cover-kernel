# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![leaderboard rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Nebulanime/minimum-vertex-cover-kernel/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![bounty reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Nebulanime/minimum-vertex-cover-kernel/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover for undirected graphs with up to 40 vertices, implemented in pure Python 3.13 standard library.

## Algorithm

- Parse integers directly from the input bytes and build adjacency bitmasks, which deduplicates repeated and reversed edges.
- Split each graph into connected components.
- Solve bipartite components through maximum matching and Konig's theorem.
- Solve other components with `MVC = n - MIS`, computing a maximum independent set as a maximum clique in the complement using bitmask branch-and-bound, greedy coloring bounds, a greedy clique seed, and descending-degree ordering.

The implementation is deterministic and exact for every input.

## Usage

Run from the repository root:

```sh
python3 -P -s main.py
```

The program reads the single `/input/<id>.in` file and writes one minimum vertex cover size per graph to `/output/<id>.out`, with one LF-terminated integer per line.

## License

MIT. See `LICENSE`.
