"""Advent of Code 2026 - Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # allow `python solutions/dayXX.py`

from aoc import lines, bfs
from collections import defaultdict

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
EXAMPLE_PART1 = 6  # expected example answer for part 1
EXAMPLE_PART2 = "12,22"  # expected example answer for part 2

ANSWER_PART1 = 827  # your accepted answer, to catch regressions when refactoring
ANSWER_PART2 = "43,36"


def parse(data: str):
    graph = defaultdict(set)
    for line in lines(data):
        parts = line.split("-")
        node = int(parts[0])
        neighbors = map(int, parts[1].split(","))
        for neighbor in neighbors:
            graph[neighbor].add(node)
            graph[node].add(neighbor)
    return graph


def part1(data: str):
    graph = parse(data)
    furthest = {n: max(bfs(n, lambda x: graph[x]).values()) for n in graph}
    return min(graph, key=lambda n: furthest[n])


def part2(data: str, targets=((47, 30), (29, 59), (56, 35)), answer_node=2026):
    graph = parse(data)
    transformations = [
        lambda r, c: (r, c),
        lambda r, c: (c, -r),
        lambda r, c: (-r, -c),
        lambda r, c: (-c, r),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (c, r),
        lambda r, c: (-c, -r),
        ]
    corners = [n for n in graph if len(graph[n]) == 2]
    dist_from_corner_0 = bfs(corners[0], lambda x: graph[x])
    side_length = max(dist_from_corner_0.values()) // 2
    adjacent_corner = next(n for n in corners if dist_from_corner_0[n] == side_length)
    dist_from_corner_1 = bfs(adjacent_corner, lambda x: graph[x])

    def get_node_coordinates(node):
        r = (dist_from_corner_0[node] + dist_from_corner_1[node] - side_length) // 2
        c = (dist_from_corner_0[node] - dist_from_corner_1[node] + side_length) // 2
        return (r, c)

    node_1 = get_node_coordinates(1)
    target_node_1, target_node_2, target_node_3 = targets

    for transform in transformations:
        x1, y1 = transform(*node_1)
        dx, dy = target_node_1[0] - x1, target_node_1[1] - y1

        def place(node):
            x, y = transform(*get_node_coordinates(node))
            return (x + dx, y + dy)

        if place(2) == target_node_2 and place(3) == target_node_3:
            return ",".join(map(str, place(answer_node)))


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
    # The example uses its own targets for lights 1, 2 and 3, and asks about light 7.
    example_targets = ((11, 20), (10, 22), (12, 20))
    assert part2(EXAMPLE, example_targets, answer_node=7) == EXAMPLE_PART2


if __name__ == "__main__":
    from aoc.runner import run_day
    run_day(6)
