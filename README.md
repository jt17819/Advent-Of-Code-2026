# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python (3.10+, stdlib only).

## Setup

```powershell
python -m pip install -e ".[dev]"   # or just: python -m pip install pytest
```

`inputs/` is git-ignored — AoC asks that puzzle inputs aren't shared publicly.

## Daily workflow

```powershell
python -m aoc new 5            # creates solutions/day05.py and an empty inputs/day05.txt
# paste the example into EXAMPLE and its answer into EXAMPLE_PART1, write part1()
python -m aoc run 5 -e         # run on the example (OK/WRONG vs EXAMPLE_PART1/2)
python -m pytest solutions/day05.py
# paste your puzzle input into inputs/day05.txt
python -m aoc run 5 -p 1       # run on your real input, timed
# once accepted, record it as ANSWER_PART1 in solutions/day05.py
```

Other commands:

| Command | What it does |
| --- | --- |
| `python -m aoc run` | Run every day — after a refactor, confirms results still match `ANSWER_PART1/2` |
| `python -m pytest` | Run all example tests and helper tests |
| `python solutions/day05.py` | Run a single day directly (e.g. VS Code ▶ button) |

## Layout

```
aoc/
  utils.py          parsing (lines, ints, paragraphs, grid), grid helpers, bfs, dijkstra
  runner.py         load, time and verify solutions
  day_template.txt  template used by `python -m aoc new`
solutions/dayXX.py  one file per day: EXAMPLE, answers, parse(), part1(), part2() and tests
tests/              tests for the shared helpers
inputs/dayXX.txt    your pasted puzzle inputs (git-ignored)
```

## Progress

| Day | Part 1 | Part 2 | Notes |
| --- | :---: | :---: | --- |
| [1](solutions/day01.py) | ⭐ | ⭐ | Dusty Shed: Count occurrences; product of the 3 most / 3 least common numbers |
| [2](solutions/day02.py) | ⭐ | ⭐ | Fulminating Farmland: Forward distance around the `roygbv` wheel; part 2 reorders (r's first, then descending) to maximise it |
| [3](solutions/day03.py) | ⭐ | ⭐ | Foggy Forest: Count squares of trees; part 1 upright (diagonal corner pairs), part 2 any angle (rotate each side 90°, ÷4) |
| [4](solutions/day04.py) | ⭐ | ⭐ | Perilous Pier: Shortest repeating pattern with `?` wildcards; part 1 sums it per line (whole line if nothing shorter), part 2 finds it for all lines joined together |
| [5](solutions/day05.py) | ⭐ | ⭐ | Rhythmic Factory: BFS over calculator button presses from 0, summing every distinct value; part 1 up to 3 presses, part 2 unlimited presses with values capped below 10,000 |
| [6](solutions/day06.py) | ⭐ | ⭐ | Obscured Airfield: Graph is a square grid; part 1 finds the centre (smallest max BFS distance), part 2 rebuilds coordinates from two corner BFSs, then tries 8 rotations/flips + a shift to match lights 1–3 |
| [7](solutions/day07.py) | ⭐ | ⭐ | Lava Flows: Part 1 follows location rules recursively to find `SHOVEL`; part 2 keeps repeated rules and cancels unknowns with Gaussian elimination to find `X` |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
