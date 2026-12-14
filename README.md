# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/nyaa-desu/makefun-vertex-cover-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/nyaa-desu/makefun-vertex-cover-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of up to 64 undirected
graphs of up to 40 vertices, in pure Python 3.13 (standard library only).

## Algorithm

Minimum vertex cover = N − maximum independent set (MIS), and an MIS of
G is a maximum clique of the complement graph. Each connected component
is solved separately with a bit-parallel branch-and-bound maximum-clique
search on the complement (BBMC style):

- candidates are a Python-int bitmask;
- a greedy colouring of the complement — a clique cover of G, computed
  with bitwise ANDs — bounds how much the clique can still grow;
- vertices are branched on in decreasing colour order, pruning whenever
  depth + colour cannot beat the incumbent;
- vertices are relabelled by increasing degree in G first, which makes
  the colouring much tighter on sparse graphs, and the relabelled
  adjacency is built from whichever of G or its complement is sparser;
- a greedy independent set seeds the incumbent bound.

Duplicate edges collapse naturally in the adjacency bitmasks.

## Run

`python3 -P -s main.py` reads the only `<id>.in` file in `/input`
(or `$MAKEFUN_INPUT_DIR`) and writes `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`), one exact cover size per line.
