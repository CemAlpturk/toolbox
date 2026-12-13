"""Grid helpers. Positions are (row, col) tuples, with row 0 at the top."""

from collections.abc import Sequence

Pos = tuple[int, int]

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
STRAIGHT = (UP, DOWN, LEFT, RIGHT)
DIAGONAL = ((-1, -1), (-1, 1), (1, -1), (1, 1))


def neighbors4(pos: Pos, size: tuple[int, int] | None = None) -> list[Pos]:
    """Cells above, below, left and right of pos.

    Pass size as (rows, cols) to drop cells outside the grid.
    """
    return _around(pos, STRAIGHT, size)


def neighbors8(pos: Pos, size: tuple[int, int] | None = None) -> list[Pos]:
    """Like neighbors4, but including the diagonals."""
    return _around(pos, STRAIGHT + DIAGONAL, size)


def find(grid: Sequence[Sequence[str]], char: str) -> Pos:
    """Position of the first char in the grid, reading row by row.

    Raises ValueError if it is not there.
    """
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == char:
                return r, c
    raise ValueError(f"{char!r} is not in the grid")


def _around(
    pos: Pos, steps: tuple[Pos, ...], size: tuple[int, int] | None
) -> list[Pos]:
    r, c = pos
    cells = [(r + dr, c + dc) for dr, dc in steps]
    if size is None:
        return cells
    rows, cols = size
    return [(r, c) for r, c in cells if 0 <= r < rows and 0 <= c < cols]
