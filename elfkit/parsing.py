"""Helpers for picking apart puzzle input."""

import re
from collections.abc import Iterable


def ints(text: str) -> list[int]:
    """All integers in text.

    A minus sign right after a digit is read as a separator, so "5-8" gives
    [5, 8] while "5,-8" gives [5, -8].
    """
    return [int(n) for n in re.findall(r"(?<!\d)-?\d+", text)]


def blocks(lines: Iterable[str]) -> list[list[str]]:
    """Split lines into groups separated by one or more empty lines."""
    groups: list[list[str]] = [[]]
    for line in lines:
        if line:
            groups[-1].append(line)
        elif groups[-1]:
            groups.append([])
    return [group for group in groups if group]
