import tkinter as tk
from backend.grid import Grid
from controller.listener import Listener
from view.visualizer import Visualizer


class GameOfLifeGUI:
    def __init__(self, root, rows=25, cols=25, cell_size=20):
        self.root = root
        self.root.title("Game of Life")

        # backend model
        self.grid = Grid(rows, cols)

        # canvas
        self.canvas = tk.Canvas(
            root,
            width=cols * cell_size,
            height=rows * cell_size,
            bg="white",
        )
        self.canvas.pack()

        # view + controller
        self.visualizer = Visualizer(self.canvas, self.grid, cell_size)
        self.listener = Listener(self.grid, self.redraw)

        # controls
        controls = tk.Frame(root)
        controls.pack(pady=10)

        tk.Button(controls, text="Start", command=lambda: self.listener.start(self.root)).pack(side=tk.LEFT, padx=5)
        tk.Button(controls, text="Stop", command=self.listener.stop).pack(side=tk.LEFT, padx=5)
        tk.Button(controls, text="Step", command=self.listener.step).pack(side=tk.LEFT, padx=5)
        tk.Button(controls, text="Clear", command=self.listener.clear).pack(side=tk.LEFT, padx=5)

        # ONE click binding (only!)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.redraw()

    def handle_click(self, event):
        size = self.visualizer.cell_size
        c = event.x // size
        r = event.y // size
        self.listener.toggle_cell(r, c)

    def redraw(self):
        self.visualizer.draw()