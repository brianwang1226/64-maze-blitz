# 64-Maze Blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/brianwang1226/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/brianwang1226/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python maze solver: bidirectional breadth-first search over a flat grid padded with walls, expanding one full level at a time from the side with the smaller frontier, with flat integer distance arrays and C-level parsing.

## Run

```sh
python3.13 main.py
```

Reads the one case from `/input/<id>.in`, writes the answers to `/output/<id>.out`.

## Input / output

- Input: first line `T` (number of mazes), then per maze a line `R C` followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit).
- Output: one line per maze, the fewest steps from `S` to `E`, or `-1` when unreachable.

## Competition

64-Maze Blitz: Fastest Python Solver Wins — $2, top 3 paid ($1 / $0.60 / $0.40). Every hidden case must be answered exactly; among those that do, the least CPU time wins. Deadline 2026-12-15 09:00 CST.
