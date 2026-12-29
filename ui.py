"""
Simple graphical interface for the Sudoku game.
All the game logic lives in main.py - this file only draws it.
"""
import copy
import tkinter as tk

from main import EASY, fill_diag, fill_board, delete_cells

CELL_FONT = ("Arial", 18)


class SudokuUI:
  def __init__(self, root):
    self.root = root
    self.root.title("Sudoku")
    self.root.resizable(False, False)

    grid = tk.Frame(root, bg="black", padx=2, pady=2)
    grid.pack(padx=15, pady=15)

    # allow only an empty cell or a single digit 1-9
    only_digit = (root.register(self.is_digit), "%P")

    self.cells = []
    for row in range(9):
      cells_row = []
      for col in range(9):
        cell = tk.Entry(grid, width=2, font=CELL_FONT, justify="center",
                        relief="flat", validate="key",
                        validatecommand=only_digit)
        # wider gap between the 3x3 boxes
        cell.grid(row=row, column=col, ipady=5,
                  padx=(3 if col % 3 == 0 and col != 0 else 1, 0),
                  pady=(3 if row % 3 == 0 and row != 0 else 1, 0))
        cells_row.append(cell)
      self.cells.append(cells_row)

    self.message = tk.Label(root, font=("Arial", 12))
    self.message.pack()

    buttons = tk.Frame(root)
    buttons.pack(pady=10)
    tk.Button(buttons, text="New Game", command=self.new_game).pack(side="left", padx=5)
    tk.Button(buttons, text="Check", command=self.check).pack(side="left", padx=5)
    tk.Button(buttons, text="Solve", command=self.solve).pack(side="left", padx=5)

    self.new_game()

  def is_digit(self, text):
    return text == "" or (len(text) == 1 and text in "123456789")

  def new_game(self):
    board = fill_board(fill_diag())
    self.solution = copy.deepcopy(board)
    self.puzzle = delete_cells(board, EASY)

    for row in range(9):
      for col in range(9):
        cell = self.cells[row][col]
        cell.config(state="normal", fg="blue", bg="white")
        cell.delete(0, "end")
        if self.puzzle[row][col] is not None:
          cell.insert(0, str(self.puzzle[row][col]))
          cell.config(state="readonly", fg="black", readonlybackground="#dddddd")
    self.message.config(text="Good luck!")

  def check(self):
    mistakes = 0
    empty = 0
    for row in range(9):
      for col in range(9):
        if self.puzzle[row][col] is not None:
          continue
        cell = self.cells[row][col]
        value = cell.get()
        cell.config(bg="white")
        if value == "":
          empty += 1
        elif int(value) != self.solution[row][col]:
          cell.config(bg="#ffaaaa")
          mistakes += 1

    if mistakes:
      self.message.config(text=f"Mistakes: {mistakes}")
    elif empty:
      self.message.config(text=f"No mistakes so far, {empty} cells left")
    else:
      self.message.config(text="You solved it!")

  def solve(self):
    for row in range(9):
      for col in range(9):
        if self.puzzle[row][col] is None:
          cell = self.cells[row][col]
          cell.config(bg="white")
          cell.delete(0, "end")
          cell.insert(0, str(self.solution[row][col]))
    self.message.config(text="Solved")


if __name__ == "__main__":
  window = tk.Tk()
  SudokuUI(window)
  window.mainloop()
