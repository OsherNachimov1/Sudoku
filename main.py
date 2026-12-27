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

def fill_board(board, idx=None, idy=None):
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

def delete_cells(board, amount):
  while 0 < amount:
    counter = 0
    i = random.randint(0, 8)
    j = random.randint(0, 8)
    while board[i][j] == None:
      i = random.randint(0, 8)
      j = random.randint(0, 8)
    temp = board[i][j]
    board[i][j] = None
    for num in range(1, 10):
      if is_valid(num, i, j, board):
        counter += 1
    if counter == 1:
      amount -= 1
    else:
      board[i][j] = temp
  return board
    



game = fill_diag()
fill_board(game)
game = delete_cells(game, 35)
print(game)


