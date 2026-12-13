# Toolbox

Two Python packages for coding puzzles:

- `elfkit`: small helpers for Advent of Code and Everybody Codes. Use this for new solutions.
- `toolbox`: the older library. It stays as it is, because existing solutions import it.

## elfkit

Positions are `(row, col)` tuples, with row 0 at the top. The examples use this grid:

```python
grid = [
    "S.#.",
    ".##.",
    "...E",
]
size = len(grid), len(grid[0])
```

### Grids

```python
from elfkit import find, neighbors4, neighbors8

find(grid, "S")           # (0, 0)
neighbors4((0, 0), size)  # [(1, 0), (0, 1)]
neighbors8((0, 0), size)  # [(1, 0), (0, 1), (1, 1)]
```

Leave out `size` for a grid without edges.

### Searches

Both searches take a start and a function that returns a node's neighbours. A node can be anything hashable, such as `(position, direction)`.

```python
from elfkit import bfs, dijkstra

def open_cells(pos):
    return [(r, c) for r, c in neighbors4(pos, size) if grid[r][c] != "#"]

dist = bfs(find(grid, "S"), open_cells)
dist[find(grid, "E")]  # 5
```

For `dijkstra`, the function returns `(node, cost)` pairs:

```python
roads = {"a": [("b", 10), ("c", 1)], "b": [], "c": [("b", 2)]}
dijkstra("a", roads.get)  # {'a': 0, 'c': 1, 'b': 3}
```

Nodes that can't be reached are missing from the result. Pass `goal=` to stop early.

### Parsing

```python
from elfkit import blocks, ints

ints("p=<-4,0,12>")          # [-4, 0, 12]
ints("5-8")                  # [5, 8]
blocks(["a", "b", "", "c"])  # [['a', 'b'], ['c']]
```

### Cycles

`find_cycle` tells you when a simulation starts repeating, so you can skip most of the steps:

```python
from elfkit import find_cycle

def step(n):
    return n * 2 % 12

first, length = find_cycle(step, 1)  # (2, 2)

state = 1
for _ in range(first + (1_000_000_000 - first) % length):
    state = step(state)
state  # 4
```

### Groups

```python
from elfkit import UnionFind

groups = UnionFind("abcd")
groups.union("a", "b")  # True, or False if they were already together
groups.count            # 3
groups.size("a")        # 2
groups.sizes()          # [2, 1, 1]
```

## Tests

```bash
uv run --no-project --with pytest --with numpy python -m pytest
```
