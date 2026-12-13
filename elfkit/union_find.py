"""Union-find, for joining things into groups."""

from collections.abc import Hashable, Iterable
from typing import Generic, TypeVar

Item = TypeVar("Item", bound=Hashable)


class UnionFind(Generic[Item]):
    """Tracks which items are in the same group.

    Every item starts in a group of its own. Items not passed in up front are
    added the first time they are used. `count` is the number of groups.
    """

    def __init__(self, items: Iterable[Item] = ()) -> None:
        self._parent: dict[Item, Item] = {}
        self._size: dict[Item, int] = {}
        self.count = 0
        for item in items:
            self.find(item)

    def find(self, item: Item) -> Item:
        """The item that stands for item's group."""
        parent = self._parent
        if item not in parent:
            parent[item] = item
            self._size[item] = 1
            self.count += 1
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(self, a: Item, b: Item) -> bool:
        """Join the groups of a and b. False if they were already together."""
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self._size[a] < self._size[b]:
            a, b = b, a
        self._parent[b] = a
        self._size[a] += self._size.pop(b)
        self.count -= 1
        return True

    def size(self, item: Item) -> int:
        """Number of items in item's group."""
        return self._size[self.find(item)]

    def sizes(self) -> list[int]:
        """Size of every group, largest first."""
        return sorted(self._size.values(), reverse=True)
