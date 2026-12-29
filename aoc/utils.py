"""Parsing, grid and search helpers that come up again and again in AoC."""

from __future__ import annotations

import heapq
import re
from collections import deque
from collections.abc import Callable, Hashable, Iterable, Iterator
from typing import TypeVar

T = TypeVar("T", bound=Hashable)

__all__ = [
    "lines", "paragraphs", "ints", "positive_ints", "floats", "words", "grid",
    "Point", "DIRS4", "DIRS8", "UP", "DOWN", "LEFT", "RIGHT",
    "add", "neighbours4", "neighbours8", "in_bounds", "manhattan", "show_grid",
    "bfs", "dijkstra", "chunks", "sliding", "sign",
]

# ---------------------------------------------------------------- parsing


def lines(data: str) -> list[str]:
    """Split input into lines (no trailing blank line)."""
    return data.strip("\n").splitlines()


def paragraphs(data: str) -> list[str]:
    """Split input into blank-line separated blocks."""
    return [p for p in re.split(r"\n\s*\n", data.strip("\n")) if p]


def ints(text: str) -> list[int]:
    """All integers in a string, including negatives: 'x=-3, y=12' -> [-3, 12]."""
    return [int(n) for n in re.findall(r"-?\d+", text)]


def positive_ints(text: str) -> list[int]:
    """All integers ignoring '-' signs (useful for ranges like '3-7')."""
    return [int(n) for n in re.findall(r"\d+", text)]


def floats(text: str) -> list[float]:
    return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+", text)


# ---------------------------------------------------------------- grids
# Points are (row, col) tuples; row grows downwards.

Point = tuple[int, int]
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS4: list[Point] = [UP, RIGHT, DOWN, LEFT]  # clockwise order
DIRS8: list[Point] = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def grid(data: str, cast: Callable[[str], object] = str) -> dict[Point, object]:
    """Parse a character grid into {(row, col): value}."""
    return {
        (r, c): cast(ch)
        for r, row in enumerate(lines(data))
        for c, ch in enumerate(row)
    }


def add(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def neighbours4(p: Point) -> Iterator[Point]:
    for d in DIRS4:
        yield add(p, d)


def neighbours8(p: Point) -> Iterator[Point]:
    for d in DIRS8:
        yield add(p, d)


def in_bounds(p: Point, height: int, width: int) -> bool:
    return 0 <= p[0] < height and 0 <= p[1] < width


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def show_grid(g: dict[Point, object], default: str = ".") -> str:
    """Render a sparse/dense grid dict back to text (handy for debugging)."""
    rows = [p[0] for p in g]
    cols = [p[1] for p in g]
    return "\n".join(
        "".join(str(g.get((r, c), default)) for c in range(min(cols), max(cols) + 1))
        for r in range(min(rows), max(rows) + 1)
    )


# ---------------------------------------------------------------- search


def bfs(start: T, neighbours: Callable[[T], Iterable[T]]) -> dict[T, int]:
    """Unweighted shortest distance from start to every reachable node."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in neighbours(node):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def dijkstra(
    start: T, neighbours: Callable[[T], Iterable[tuple[T, int]]]
) -> dict[T, int]:
    """Weighted shortest distances. `neighbours(node)` yields (next, cost)."""
    dist = {start: 0}
    heap: list[tuple[int, int, T]] = [(0, 0, start)]
    counter = 1  # tie-breaker so nodes never need to be comparable
    while heap:
        d, _, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for nxt, cost in neighbours(node):
            nd = d + cost
            if nxt not in dist or nd < dist[nxt]:
                dist[nxt] = nd
                heapq.heappush(heap, (nd, counter, nxt))
                counter += 1
    return dist


# ---------------------------------------------------------------- misc


def chunks(seq: list, n: int) -> list[list]:
    return [seq[i : i + n] for i in range(0, len(seq), n)]


def sliding(seq: list, n: int) -> list[list]:
    return [seq[i : i + n] for i in range(len(seq) - n + 1)]


def sign(x: int) -> int:
    return (x > 0) - (x < 0)
