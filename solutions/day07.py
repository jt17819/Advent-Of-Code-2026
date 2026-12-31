"""Advent of Code 2026 - Day 7: Lava Flows
https://adventofcode.com/2026/day/7
"""

import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import *  # noqa: E402,F401,F403  (lines, ints, grid, bfs, ...)

EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
EXAMPLE_PART1 = "10185,13797"  # expected example answer for part 1
EXAMPLE_PART2 = "7,11"  # expected example answer for part 2

ANSWER_PART1 = "19379,10762"  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = "17818,10125"


def iter_instructions(data: str):
    for line in lines(data):
        if " is at " in line:
            name, coords = line.split(" is at ")
            x, y = map(int, coords.split(","))
            yield name, {"op": "at", "coords": (x, y)}
        elif " from " in line:
            name, rest = line.split(" is ")
            offset, relative = rest.split(" from ")
            offset_x, offset_y = map(int, offset.split(","))
            yield name, {"op": "from", "offset": (offset_x, offset_y), "relative": relative}
        elif " between " in line:
            name, rest = line.split(" is between ")
            a, b = rest.split(" and ")
            yield name, {"op": "between", "a": a, "b": b}


def parse(data: str):
    return dict(iter_instructions(data))


def get_location(name, instructions) -> tuple[int, int]:
    instr = instructions[name]
    if instr["op"] == "at":
        return instr["coords"]
    if instr["op"] == "from":
        rel = instr["relative"]
        rel_coords = get_location(rel, instructions)
        ox, oy = instr["offset"]
        rx, ry = rel_coords
        return (rx + ox, ry + oy)
    if instr["op"] == "between":
        a, b = instr["a"], instr["b"]
        a_coords = get_location(a, instructions)
        b_coords = get_location(b, instructions)
        ax, ay = a_coords
        bx, by = b_coords
        return ((ax + bx) // 2, (ay + by) // 2)
    raise ValueError(f"Unknown operation for {name}: {instr['op']}")


def part1(data: str):
    instructions = parse(data)
    start = "SHOVEL"
    location = get_location(start, instructions)
    return ",".join(map(str, location))


def part2(data: str):
    pivots: dict[str, tuple[dict[str, Fraction], Fraction, Fraction]] = {}

    def eliminate(row: dict[str, Fraction], x: Fraction, y: Fraction):
        # Cancel matching leading variables, applying each row operation to both axes.
        while row and (pivot := min(row)) in pivots:
            known_row, known_x, known_y = pivots[pivot]
            scale = row[pivot] / known_row[pivot]
            for name, coeff in known_row.items():
                remaining = row.get(name, 0) - scale * coeff
                if remaining:
                    row[name] = remaining
                else:
                    row.pop(name, None)
            x -= scale * known_x
            y -= scale * known_y
        return x, y

    for name, instr in iter_instructions(data):
        terms = Counter({name: 1})
        x = y = 0
        if instr["op"] == "at":
            x, y = instr["coords"]
        elif instr["op"] == "from":
            terms[instr["relative"]] -= 1
            x, y = instr["offset"]
        else:
            # A midpoint rule is 2 * midpoint - endpoint_a - endpoint_b = 0.
            terms[name] += 1
            terms[instr["a"]] -= 1
            terms[instr["b"]] -= 1

        row = {term: Fraction(coeff) for term, coeff in terms.items() if coeff}
        rhs_x, rhs_y = eliminate(row, Fraction(x), Fraction(y))
        if row:
            pivots[min(row)] = row, rhs_x, rhs_y
        elif rhs_x or rhs_y:
            raise ValueError(f"Conflicting location instructions for {name}")

    # Reduce X = 0 against the known equations; its value is the negative residual.
    row = {"X": Fraction(1)}
    x_residual, y_residual = eliminate(row, Fraction(0), Fraction(0))
    if row:
        raise ValueError("The instructions do not uniquely determine X")
    return f"{-x_residual},{-y_residual}"


def test_part1():
    if EXAMPLE_PART1 is None:
        import pytest
        pytest.skip("no example answer yet")
    assert part1(EXAMPLE) == EXAMPLE_PART1


def test_part2():
    data = """\
X is between A and B
MID is between A and B
MARKER is +3,-2 from MID
MARKER is +3,-2 from C
C is at 7,11
"""
    assert part2(data) == EXAMPLE_PART2


def test_part2_underdetermined():
    import pytest

    with pytest.raises(ValueError, match="do not uniquely determine X"):
        part2("X is between A and B\nA is at 7,11")


if __name__ == "__main__":
    from aoc.runner import run_day
    run_day(7)
