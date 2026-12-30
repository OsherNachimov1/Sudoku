import main
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
def run_tests():
    seed="123456789"
    board_seed = main.fill_diag(seed)
    assert isinstance(board_seed, list), "Output must be a list"
    for i in range(9):
        for j in range(9):
            if i==j:
                assert board_seed[i][j] == int(seed[i]), (f"Expected number is {seed[i]} at [{i}][{j}], got {board_seed[i][j]}")
            else:
                assert board_seed[i][j] is None, (f"Expected None at [{i}][{j}]")

    board_diag = main.fill_diag()
    assert isinstance(board_diag, list), "Output must be a list"
    for i in range(9):
        for j in range(9):
            if i==j:
                assert board_diag[i][j] in nums, (f"Expected number at [{i}][{j}]")
            else:
                assert board_diag[i][j] is None, (f"Expected None at [{i}][{j}]")

    full_board = main.fill_board(board_diag)
    assert isinstance(full_board, list), "Output must be a list"
    for i in range(9):
        for j in range(9):
            assert full_board[i][j] in nums, (f"Expected number at [{i}][{j}]")

    game_board = main.delete_cells(full_board, 10)
    count=0
    assert isinstance(game_board, list), "Output must be a list"
    for i in range(9):
        for j in range(9):
            if game_board[i][j] is None:
                count+=1
    assert count == 10, (f"Expected 10 empty cells, got {count}")

    print("All tests passed!")

if __name__ == "__main__":
    run_tests()