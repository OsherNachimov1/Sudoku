import random
import copy
import sys

EASY = 35
MEDIUM = 46
HARD = 52
EXPERT = 57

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
  while 0 < amount:
    solutions = 0
    i = random.randint(0, 8)
    j = random.randint(0, 8)
    while board[i][j] == None:
        i = random.randint(0, 8)
        j = random.randint(0, 8)
    temp = board[i][j]
    board[i][j] = None
    cpy_board = copy.deepcopy(board)
    solutions = count_solutions(cpy_board)
    if solutions == 1:
        amount -= 1
    else:
        board[i][j] = temp
  return board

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
  """   args = sys.argv[1:]
    for arg in args:
      if arg == "-s":
        print()
      if arg == "-d":
        print()"""
  game = fill_diag()
  game = fill_board(game)
  game = delete_cells(game, EASY)
  print_board(game)

if __name__ == "__main__":
  main()