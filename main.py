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