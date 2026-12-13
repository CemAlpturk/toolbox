import pytest

from elfkit import (
    UnionFind,
    bfs,
    blocks,
    dijkstra,
    find,
    find_cycle,
    ints,
    neighbors4,
    neighbors8,
)

MAZE = [
    "S.#.",
    ".##.",
    "...E",
]


def open_cells(pos):
    size = (len(MAZE), len(MAZE[0]))
    return [(r, c) for r, c in neighbors4(pos, size) if MAZE[r][c] != "#"]


# Grid


def test_neighbors4_without_size_goes_outside_the_grid() -> None:
    assert set(neighbors4((0, 0))) == {(-1, 0), (1, 0), (0, -1), (0, 1)}


def test_neighbors8_surrounds_the_cell() -> None:
    expected = {(r, c) for r in range(4, 7) for c in range(4, 7)} - {(5, 5)}
    cells = neighbors8((5, 5))
    assert len(cells) == 8
    assert set(cells) == expected


@pytest.mark.parametrize(
    "pos, four, eight",
    [((0, 0), 2, 3), ((2, 3), 2, 3), ((0, 1), 3, 5), ((1, 1), 4, 8)],
)
def test_neighbors_stay_inside_size(pos, four, eight) -> None:
    assert len(neighbors4(pos, (3, 4))) == four
    assert len(neighbors8(pos, (3, 4))) == eight


def test_neighbors_of_a_single_cell_grid() -> None:
    assert neighbors4((0, 0), (1, 1)) == []
    assert neighbors8((0, 0), (1, 1)) == []


def test_find() -> None:
    assert find(MAZE, "E") == (2, 3)
    assert find([["a", "b"], ["b", "b"]], "b") == (0, 1)


def test_find_missing() -> None:
    with pytest.raises(ValueError):
        find(MAZE, "X")


# Search


def test_bfs_distances() -> None:
    dist = bfs((0, 0), open_cells)
    assert dist[(0, 0)] == 0
    assert dist[(0, 1)] == 1
    assert dist[(2, 3)] == 5
    assert dist[(0, 3)] == 7
    assert (0, 2) not in dist


def test_bfs_stops_at_goal() -> None:
    dist = bfs(0, lambda n: [n + 1], goal=10)
    assert dist[10] == 10


def test_bfs_start_is_goal() -> None:
    assert bfs(0, lambda n: [n + 1], goal=0) == {0: 0}


def test_bfs_unreachable_goal() -> None:
    assert "z" not in bfs("a", {"a": ["b"], "b": ["a"]}.get, goal="z")


def test_dijkstra_prefers_the_cheaper_detour() -> None:
    edges = {"a": [("b", 10), ("c", 1)], "c": [("b", 2)], "b": [("d", 1)], "d": []}
    assert dijkstra("a", edges.get) == {"a": 0, "c": 1, "b": 3, "d": 4}


def test_dijkstra_matches_bfs_when_all_steps_cost_one() -> None:
    dist = dijkstra((0, 0), lambda p: [(q, 1) for q in open_cells(p)])
    assert dist == bfs((0, 0), open_cells)


def test_dijkstra_goal() -> None:
    dist = dijkstra(0, lambda n: [(n + 1, 2), (n + 2, 3)], goal=10)
    assert dist[10] == 15
    assert max(dist.values()) == 15


def test_dijkstra_start_is_goal() -> None:
    assert dijkstra(0, lambda n: [(n + 1, 1)], goal=0) == {0: 0}


def test_dijkstra_unreachable_goal() -> None:
    assert "z" not in dijkstra("a", {"a": [("b", 1)], "b": []}.get, goal="z")


def test_dijkstra_ties_between_nodes_that_cannot_be_ordered() -> None:
    edges = {"a": [(1, 1), ("b", 1), (None, 1), ((0, 0), 1)]}
    dist = dijkstra("a", lambda n: edges.get(n, []))
    assert dist == {"a": 0, 1: 1, "b": 1, None: 1, (0, 0): 1}


def test_dijkstra_rejects_negative_costs() -> None:
    with pytest.raises(ValueError):
        dijkstra("a", {"a": [("b", -1)], "b": []}.get)


def test_searches_handle_long_paths() -> None:
    n = 50_000
    assert bfs(0, lambda i: [i + 1] if i < n else [])[n] == n
    assert dijkstra(0, lambda i: [(i + 1, 1)] if i < n else [])[n] == n


# Parsing


@pytest.mark.parametrize(
    "text, expected",
    [
        ("p=<-4,0,12>, v=<1,-20,0>", [-4, 0, 12, 1, -20, 0]),
        ("Button A: X+94, Y+34", [94, 34]),
        ("5-8,10-14", [5, 8, 10, 14]),
        ("5 -8", [5, -8]),
        ("007", [7]),
        ("no numbers", []),
        ("", []),
    ],
)
def test_ints(text, expected) -> None:
    assert ints(text) == expected


def test_blocks() -> None:
    assert blocks(["a", "b", "", "c"]) == [["a", "b"], ["c"]]


def test_blocks_ignores_extra_empty_lines() -> None:
    assert blocks(["", "a", "", "", "b", ""]) == [["a"], ["b"]]
    assert blocks([]) == []


# Cycles


def test_find_cycle_back_to_the_start() -> None:
    assert find_cycle(lambda n: (n + 1) % 5, 0) == (0, 5)


def test_find_cycle_that_starts_late() -> None:
    # 0 1 2 3 4 5 6 3 4 5 6 ...
    def step(n: int) -> int:
        return 3 if n == 6 else n + 1

    first, length = find_cycle(step, 0)
    assert (first, length) == (3, 4)

    state = 0
    for n in range(50):
        if n >= first:
            skipped = 0
            for _ in range(first + (n - first) % length):
                skipped = step(skipped)
            assert skipped == state
        state = step(state)


def test_find_cycle_state_that_never_changes() -> None:
    assert find_cycle(lambda s: s, "still") == (0, 1)


# Union-find


def test_union_find() -> None:
    uf = UnionFind("abcde")
    assert uf.count == 5
    assert uf.union("a", "b")
    assert uf.union("c", "d")
    assert uf.union("b", "d")
    assert not uf.union("a", "c")
    assert uf.find("a") == uf.find("d") != uf.find("e")
    assert uf.count == 2
    assert uf.size("c") == 4
    assert uf.sizes() == [4, 1]


def test_union_find_adds_items_when_first_used() -> None:
    uf = UnionFind()
    assert uf.count == 0
    uf.union((0, 0), (0, 1))
    assert uf.size((9, 9)) == 1
    assert uf.count == 2


def test_union_find_long_chain() -> None:
    uf = UnionFind(range(50_000))
    for i in range(49_999):
        uf.union(i, i + 1)
    assert uf.count == 1
    assert uf.sizes() == [50_000]
