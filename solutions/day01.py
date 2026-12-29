"""Advent of Code 2026 - Day 1: <title>
https://adventofcode.com/2026/day/1
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import ints

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
EXAMPLE_PART1 = 186276  # expected example answer for part 1
EXAMPLE_PART2 = 193050  # expected example answer for part 2

ANSWER_PART1 = 136963232  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = 482478000


def parse(data: str):
    return ints(data)


def part1(data: str):
    k = 3
    parsed = parse(data)
    count = {}
    for n in parsed:
        count[n] = count.get(n, 0) + 1
    sorted_counts = sorted(count.items(), key=lambda x: x[1], reverse=True)
    ans = 1
    for i in range(k):
        ans *= sorted_counts[i][0]
    return ans


def part2(data: str):
    k = 3
    parsed = parse(data)
    count = {}
    for n in parsed:
        count[n] = count.get(n, 0) + 1
    sorted_counts = sorted(count.items(), key=lambda x: x[1])
    ans = 1
    for i in range(k):
        ans *= sorted_counts[i][0]
    return ans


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
    run_day(1)
