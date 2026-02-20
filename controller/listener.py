from backend.grid import Grid
from backend.rules import next_generation


class Listener:
    def __init__(self, grid: Grid, redraw_callback):
        self.grid = grid
        self.redraw = redraw_callback
        self.running = False
        self.delay_ms = 200  # speed

    def toggle_cell(self, r: int, c: int):
        self.grid.toggle(r, c)
        self.redraw()

    def step(self):
        self.grid.live = next_generation(self.grid.rows, self.grid.cols, self.grid.live)
        self.redraw()

    def clear(self):
        self.grid.clear()
        self.redraw()

    def start(self, root):
        if self.running:
            return
        self.running = True
        self._loop(root)

    def _loop(self, root):
        if not self.running:
            return
        self.step()
        root.after(self.delay_ms, lambda: self._loop(root))

    def stop(self):
        self.running = False