"""Searches that take a function returning a node's neighbours.

Nodes can be anything hashable: a position, or a tuple describing a state.
"""

from collections import deque
from collections.abc import Callable, Hashable, Iterable
from heapq import heappop, heappush
from itertools import count
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def bfs(
    start: Node,
    neighbors: Callable[[Node], Iterable[Node]],
    goal: Node | None = None,
) -> dict[Node, int]:
    """Fewest steps from start to every node it can reach.

    Nodes that cannot be reached are missing from the result. With a goal, the
    search stops once it is found, so the other distances may be incomplete.
    """
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if goal is not None and node == goal:
            break
        for nxt in neighbors(node):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def dijkstra(
    start: Node,
    neighbors: Callable[[Node], Iterable[tuple[Node, float]]],
    goal: Node | None = None,
) -> dict[Node, float]:
    """Lowest cost from start to every node it can reach.

    neighbors returns (node, cost) pairs, and costs cannot be negative. Nodes
    that cannot be reached are missing from the result. With a goal, the search
    stops once its lowest cost is known; every cost returned is still final.
    """
    done: dict[Node, float] = {}
    best: dict[Node, float] = {start: 0}
    # The counter settles ties, so nodes themselves are never compared
    tie = count()
    heap: list[tuple[float, int, Node]] = [(0, next(tie), start)]
    while heap:
        cost, _, node = heappop(heap)
        if node in done:
            continue
        done[node] = cost
        if goal is not None and node == goal:
            break
        for nxt, step in neighbors(node):
            if step < 0:
                raise ValueError(f"negative cost {step} from {node!r} to {nxt!r}")
            total = cost + step
            if nxt not in best or total < best[nxt]:
                best[nxt] = total
                heappush(heap, (total, next(tie), nxt))
    return done
