import tkinter as tk
from gui.main_gui import GameOfLifeGUI


def main():
    root = tk.Tk()
    GameOfLifeGUI(root, rows=25, cols=25, cell_size=20)
    root.mainloop()


if __name__ == "__main__":
    main()