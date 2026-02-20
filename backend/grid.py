from __future__ import annotations
from typing import Set, Tuple

Cell = Tuple[int, int]


class Grid:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.live: Set[Cell] = set()

    def in_bounds(self, r: int, c: int) -> bool:
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_alive(self, r: int, c: int) -> bool:
        return (r, c) in self.live

    def toggle(self, r: int, c: int) -> None:
        if not self.in_bounds(r, c):
            return
        cell = (r, c)
        if cell in self.live:
            self.live.remove(cell)
        else:
            self.live.add(cell)

    def clear(self) -> None:
        self.live.clear()