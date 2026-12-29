"""Advent of Code 2026 - Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import lines

EXAMPLE = """\
obbvb
"""
EXAMPLE_PART1 = 16  # expected example answer for part 1
EXAMPLE_PART2 = 25  # expected example answer for part 2

ANSWER_PART1 = 3315  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = 5407

PATTERN = "roygbv"


def parse(data: str):
    return lines(data)[0]


def get_mapping(pattern: str):
    return {c: i for i, c in enumerate(pattern)}


def step(current_char: str, next_char: str, mapping) -> int:
    distance = 0
    current_pos = mapping[current_char]
    next_pos = mapping[next_char]
    if next_pos <= current_pos:
        distance += len(PATTERN)
    distance += next_pos - current_pos

    return distance


def part1(data: str):
    parsed = parse(data)
    current_char = PATTERN[0]
    total_distance = 0
    mapping = get_mapping(PATTERN)

    for next_char in parsed:
        total_distance += step(current_char, next_char, mapping)
        current_char = next_char
    return total_distance


def part2(data: str):
    parsed = parse(data)
    # Reorder the pattern to maximise the distance for part 2
    step_order = [PATTERN[0]] + list(reversed(PATTERN[1:]))
    counter = {}
    for c in parsed:
        counter[c] = counter.get(c, 0) + 1
    current_char = PATTERN[0]
    total_distance = 0
    mapping = get_mapping(PATTERN)

    for char in step_order:
        if char not in counter:
            continue
        if current_char != char:
            total_distance += step(current_char, char, mapping)
            current_char = char
            counter[char] -= 1
        total_distance += step(current_char, char, mapping) * counter[char]
        counter.pop(char)

    return total_distance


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
    run_day(2)
