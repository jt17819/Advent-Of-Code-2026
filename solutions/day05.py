"""Advent of Code 2026 - Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import lines

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""
EXAMPLE_PART1 = 4268  # expected example answer for part 1
EXAMPLE_PART2 = 35332647  # expected example answer for part 2

ANSWER_PART1 = 17847  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = 44938430


def parse(data: str):
    # Remove brackets and split by spaces
    return [token.strip("[]") for token in lines(data)[0].split(" ")]


def compute(value: int, operation: str):
    if operation.startswith("*"):
        return value * int(operation[1:])
    elif operation.startswith("/"):
        return value // int(operation[1:])
    elif "->" in operation:
        from_char, to_char = operation.split("->")
        return int(str(value).replace(from_char, to_char))
    elif operation == "oct":
        return int(oct(value)[2:])
    elif operation == "bksp":
        return value // 10
    else:
        return value * 10 + int(operation)


def part1(data: str):
    parsed = parse(data)
    seen, frontier = {0}, {0}
    for _ in range(3):
        new_frontier = set()
        for value in frontier:
            for op in parsed:
                new_value = compute(value, op)
                if new_value not in seen:
                    seen.add(new_value)
                    new_frontier.add(new_value)
        frontier = new_frontier
    return sum(seen)


def part2(data: str):
    parsed = parse(data)
    seen, frontier = {0}, {0}
    while frontier:
        new_frontier = set()
        for value in frontier:
            for op in parsed:
                new_value = compute(value, op)
                if new_value not in seen and new_value < 10_000:
                    seen.add(new_value)
                    new_frontier.add(new_value)
        frontier = new_frontier
    return sum(seen)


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
    run_day(5)
