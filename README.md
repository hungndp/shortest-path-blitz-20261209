# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hungndp/shortest-path-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hungndp/shortest-path-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 single-source shortest path solver for
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
on make.fun. Given a large sparse directed graph with non-negative integer
edge weights, it answers every query with the exact minimum total weight, or
`-1` when the target is unreachable.

## How it works

- **One Dijkstra run per distinct query source** (binary heap, `heapq`),
  with queries grouped by source — never one search per query.
- **Early exit**: a run stops as soon as every target asked from that source
  is settled, so it never searches past the last target.
- **Touched-only reset**: distances live in a single list reused across
  sources; only nodes a run actually touched are reset afterwards, so a case
  with hundreds of sources never pays an O(N) clear per source.
- **Exact integer arithmetic throughout** — path totals reach ~10^16, past
  what a 64-bit float holds exactly, so no floats are used for distances.
- **No-edges fast path**: when M = 0, only `s == t` (cost 0) is reachable.
- Fast parsing via `map(int, data.split())`; standard library only, no
  dependencies, no network.

The program reads its case from `MAKEFUN_INPUT_DIR/<id>.in` (default
`/input`) and writes answers to `MAKEFUN_OUTPUT_DIR/<id>.out` (default
`/output`), per the competition rules. With no mounted case file it falls
back to stdin/stdout for local testing.

## Local results

- All 4 public examples pass byte-identical to the kit references
  (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`); the practice case
  (13,003 nodes / 27,207 edges / 10,000 queries) runs in ~0.15 s wall time
  including interpreter start.
- Verified exact against an independent per-source Dijkstra oracle (fresh
  distance lists, no early exit) on generated large sparse cases — all
  answers identical:
  - random sparse 15,000 nodes / 30,000 edges / 15,000 queries, 2 sources
  - long chain 20,000 nodes / 10,001 queries, 3 sources (weights to 10^12)
  - many sources: 150 small graphs, ~291 sources, 1,054 queries
  - repeated pairs: 50,000 queries over 25 pairs, 6 sources
  - many ties: weights 0/1/2, 12,345 nodes / 35,249 edges, 10,000 queries
  - no edges: 1,000 nodes, 603 queries
  - hand-made edge cases: self-loop, parallel edges, zero cycle, s == t,
    unreachable, 10^15-scale path totals
- Speedup vs a naive per-query Dijkstra baseline (same 200-query subsets,
  entry timed in-process): 32.0x (random sparse), 14.8x (long chain),
  20.2x (many ties), 6.4x (repeated pairs), 1.3x (many sources — tiny
  graphs where per-query search is already cheap).

## Run

```sh
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
