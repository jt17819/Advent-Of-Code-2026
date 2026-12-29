from aoc import Point, bfs, dijkstra, grid, ints, paragraphs, show_grid


def test_ints_handles_negatives_and_noise():
    assert ints("x=-3, y=12 -> 7") == [-3, 12, 7]


def test_paragraphs():
    assert paragraphs("a\nb\n\nc\n") == ["a\nb", "c"]


def test_grid_round_trip():
    text = "#.\n.#"
    assert show_grid(grid(text)) == text


def test_bfs_and_dijkstra_agree_on_unit_weights():
    g = grid("...\n.#.\n...")
    open_ = {p for p, v in g.items() if v == "."}

    def open_neighbours(p: Point) -> list[Point]:
        r, c = p
        return [q for q in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if q in open_]

    def weighted(p: Point) -> list[tuple[Point, int]]:
        return [(q, 1) for q in open_neighbours(p)]

    assert bfs((0, 0), open_neighbours)[(2, 2)] == 4
    assert dijkstra((0, 0), weighted)[(2, 2)] == 4
