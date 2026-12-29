"""Advent of Code 2026 - Day 3: Foggy Forest
https://adventofcode.com/2026/day/3
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import grid, show_grid

EXAMPLE = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
EXAMPLE_PART1 = 5  # expected example answer for part 1
EXAMPLE_PART2 = 6  # expected example answer for part 2

ANSWER_PART1 = 380  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = 1980


def parse(data: str):
    return grid(data)


def get_trees(parsed):
    return [cell for cell in parsed if parsed[cell] == "#"]


def part1(data: str):
    parsed = parse(data)
    trees = get_trees(parsed)
    tree_set = set(trees)
    square_count = 0
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            if (
                trees[i][0] - trees[j][0] == trees[i][1] - trees[j][1] and
                (trees[i][0], trees[j][1]) in tree_set and
                (trees[j][0], trees[i][1]) in tree_set
            ):
                square_count += 1

    return square_count


def part2(data: str):
    parsed = parse(data)
    trees = get_trees(parsed)
    tree_set = set(trees)
    square_count = 0
    for t1 in trees:
        for t2 in trees:
            if t1 == t2:
                continue
            dx = t1[0] - t2[0]
            dy = t1[1] - t2[1]
            if (t1[0] + dy, t1[1] - dx) in tree_set and (t2[0] + dy, t2[1] - dx) in tree_set:
                square_count += 1

    return square_count // 4


# `pytest` checks both parts against the example (skipped until expected values are set).
def test_part1():
    if EXAMPLE_PART1 is None:
        import pytest
        pytest.skip("no example answer yet")
    assert part1(EXAMPLE) == EXAMPLE_PART1


def test_part2():
    if EXAMPLE_PART2 is None:
        import pytest
        pytest.skip("no example answer yet")
    assert part2(EXAMPLE) == EXAMPLE_PART2


if __name__ == "__main__":
    from aoc.runner import run_day
    run_day(3)
