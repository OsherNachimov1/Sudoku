import random

def is_valid(num, row, cul, board):
  if num in board[row]:
    return False
  for idx in range(9):
    if num == board[idx][cul]:
      return False 
  for idx in range(row//3*3, row//3*3+3):
    for idy in range(cul//3*3, cul//3*3+3):
      if num == board[idx][idy]:
        return False
  return True

def fill_diag():
  board=[[None for _ in range(9)] for _ in range(9)]
  for ii in range(9):
    num = random.randint(1, 9)
    while not is_valid(num, ii, ii, board):
      num = random.randint(1, 9)
    board[ii][ii] = num
  return board
  
print(fill_diag())
