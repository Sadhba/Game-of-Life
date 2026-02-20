import tkinter as tk
from backend.grid import Grid


class Visualizer:
    def __init__(self, canvas: tk.Canvas, grid: Grid, cell_size: int = 20):
        self.canvas = canvas
        self.grid = grid
        self.cell_size = cell_size

        self.rects = [
            [None for _ in range(self.grid.cols)]
            for _ in range(self.grid.rows)
        ]

        self._build_grid()

    def _build_grid(self):
        self.canvas.delete("all")
        for r in range(self.grid.rows):
            for c in range(self.grid.cols):
                x1 = c * self.cell_size
                y1 = r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                rect = self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    outline="gray",
                    fill="white"
                )
                self.rects[r][c] = rect

    def draw(self):
        # update fills based on live set
        for r in range(self.grid.rows):
            for c in range(self.grid.cols):
                rect = self.rects[r][c]
                fill = "black" if self.grid.is_alive(r, c) else "white"
                self.canvas.itemconfig(rect, fill=fill)