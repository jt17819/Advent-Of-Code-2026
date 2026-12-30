"""Advent of Code 2026 - Day 4: Perilous Pier
https://adventofcode.com/2026/day/4
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import *  # noqa: E402,F401,F403  (lines, ints, grid, bfs, ...)

EXAMPLE = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
EXAMPLE_PART1 = 31  # expected example answer for part 1
EXAMPLE_PART2 = 16  # expected example answer for part 2

ANSWER_PART1 = 7984  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = 1999


def parse(data: str):
    return lines(data)


def check_match(pattern: str, string: str) -> bool:
    sub_pattern = list(pattern)
    sub_length = len(sub_pattern)

    for i in range(len(string)):
        if string[i] == "?":
            continue
        if sub_pattern[i % sub_length] == "?":
            sub_pattern[i % sub_length] = string[i]
        elif sub_pattern[i % sub_length] != string[i]:
            return False
    return True


def part1(data: str):
    parsed = parse(data)
    total_length = 0
    for line in parsed:
        for i in range(1, len(line) + 1):
            pattern = line[:i]
            if check_match(pattern, line):
                total_length += i
                break
    return total_length


def part2(data: str):
    parsed = parse(data)
    parsed = "".join(parsed)
    for i in range(1, len(parsed) + 1):
        pattern = parsed[:i]
        if check_match(pattern, parsed):
            return i
    return None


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
    run_day(4)
