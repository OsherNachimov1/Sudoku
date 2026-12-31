"""
Authors:  1. Osher Nachimov - אושר נחימוב
          2. Sofya Belakovsky - סופיה בלקובקי
          3. Dima Norton - דימה נורטון
"""
import random
import copy

EASY = 35
MEDIUM = 46
HARD = 52

def is_valid(num, row, col, board):
  """
    Check if the given num is legal at row X col in board 
    and return true if legal and false if illegal 
    assumes:  1) num is integer in range [1-9]
              2) row and col are integers in range [0-8]
              3) board is list of lists
  """
  if num in board[row]:
    return False
  for idx in range(9):
    if num == board[idx][col]:
      return False 
  for idx in range(row//3*3, row//3*3+3):
    for idy in range(col//3*3, col//3*3+3):
      if num == board[idx][idy]:
        return False
  return True

def fill_diag(seed=None):
  """
  Fill main diagonal with randon numbers in range [1-9]
  or with seed if given, and return the board 9x9
  assumes: seed is string, each literal in number between 1-9
           and the len is 9 
  """
  board=[[None for _ in range(9)] for _ in range(9)]
  if seed is None:
    for ii in range(9):
      num = random.randint(1, 9)
      while not is_valid(num, ii, ii, board):
        num = random.randint(1, 9)
      board[ii][ii] = num
    return board
  else:
    for ii in range(9):
      if is_valid(int(seed[ii]), ii, ii, board):
        board[ii][ii] = int(seed[ii])
    return board

def fill_board(board):
  """
  Fill the rest of the board with numbers between 1-9
  and return the full board 
  """
  for idx in range(9):
    for idy in range(9):
      if board[idx][idy] is None:
        for num in range(1, 10):
          if is_valid(num, idx, idy, board):
            board[idx][idy] = num
            if fill_board(board):
              return board
            board[idx][idy] = None
        return False
  return board

def count_solutions(board):
  """
  Count posible solutions of given board and return number of solutions
  """
  solutions = 0
  for idx in range(9):
    for idy in range(9):
      if board[idx][idy] is None:
        for num in range(1, 10):
          if is_valid(num, idx, idy, board):
            board[idx][idy] = num
            solutions += count_solutions(board)
            board[idx][idy] = None
        return solutions
  return 1

def delete_cells(board, amount):
  """
  Delete given number of cells from given board 
  that there is only one valid solution. Return the board
  assumes: 1) board is valid board
           2) amount is uint less then 57
  """

  cpy_board = copy.deepcopy(board)

  while 0 < amount:
    solutions = 0
    i = random.randint(0, 8)
    j = random.randint(0, 8)
    while cpy_board[i][j] == None:
        i = random.randint(0, 8)
        j = random.randint(0, 8)
    temp = cpy_board[i][j]
    cpy_board[i][j] = None
    solutions = count_solutions(cpy_board)
    if solutions == 1:
        amount -= 1
    else:
        cpy_board[i][j] = temp
  return cpy_board

def print_board(board):
  """
  Print the given board
  """
  for row in range(9):
    if row % 3 == 0 and row != 0:
      print("-" * 21)
    row_str = []
    for col in range(9):
      if col % 3 == 0 and col != 0:
        row_str.append("|")
      val = board[row][col]
      row_str.append("." if val is None else str(val))
    print(" ".join(row_str))

def main():
  dificulty = input("choose dificulty (easy, medium, hard): ")
  while dificulty not in "easy, medium, hard, expert":
    print("error: invalid dificulty")
    dificulty = input("choose dificulty (easy, medium, hard): ")
  if dificulty == "easy":
    dificulty = EASY
  elif dificulty == "medium":
    dificulty = MEDIUM
  elif dificulty == "hard":
    dificulty = HARD
  
  board = fill_diag()
  board_full = fill_board(board)
  board_holes = delete_cells(board_full, dificulty)
  game = copy.deepcopy(board_holes)
  print_board(game)
  end = False
  while(not end):
    x = input("enter x coordinat(0-8): ")
    while not x.isdigit() or int(x) not in range(9):
      print("error: x is not range 0-8, or x is not digit")
      x = input("enter x coordinat(0-8): ")
    col = int(x)
    y = input("enter y coordinat(0-8): ")
    while not y.isdigit() or int(y) not in range(9):
      print("error: y is not range 0-8, or y is not digit")
      y = input("enter y coordinat(0-8): ")
    row = int(y)
    num = input(f"enter number at {x},{y} coordinats: ")
    while not num.isdigit() or int(num) not in range(0,10):
      print("error: num is not in range 1-9, or num is not digit, 0 to delete")
      num = input(f"enter number at {x},{y} coordinats: ")
    num = int(num)

    if board_holes[row][col] != None:
      print("error: origin board coordinat, cant be changed")
      print_board(game)
    else:
      valid = is_valid(num, row, col, game)
      if num == 0:
        game[row][col] = None
      else:
        game[row][col] = num
      print_board(game)
      print(valid)
    if board_full == game:
      print("!!!Congratulations!!!")
      end = True

if __name__ == "__main__":
  main()