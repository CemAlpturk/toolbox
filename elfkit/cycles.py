"""Cycle detection, for simulations with far too many steps to run."""

from collections.abc import Callable, Hashable
from typing import TypeVar

State = TypeVar("State", bound=Hashable)


def find_cycle(step: Callable[[State], State], state: State) -> tuple[int, int]:
    """Return (first, length): the state after `first` steps comes back every
    `length` steps.

    step must return a new state that depends only on the one it is given.
    Never returns if the states never repeat.

    To get the state after n steps, with n >= first, this many are enough:
        first + (n - first) % length
    """
    seen: dict[State, int] = {}
    steps = 0
    while state not in seen:
        seen[state] = steps
        state = step(state)
        steps += 1
    first = seen[state]
    return first, steps - first
