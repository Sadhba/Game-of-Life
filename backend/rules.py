from __future__ import annotations
from typing import Set, Tuple

Cell = Tuple[int, int]


def next_generation(rows: int, cols: int, live: Set[Cell]) -> Set[Cell]:
    # count neighbors for all candidates (live cells and their neighbors)
    counts = {}

    for (r, c) in live:
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                rr, cc = r + dr, c + dc
                if 0 <= rr < rows and 0 <= cc < cols:
                    counts[(rr, cc)] = counts.get((rr, cc), 0) + 1

    new_live: Set[Cell] = set()
    for cell, n in counts.items():
        if cell in live:
            # survive with 2 or 3
            if n == 2 or n == 3:
                new_live.add(cell)
        else:
            # birth with exactly 3
            if n == 3:
                new_live.add(cell)

    return new_live