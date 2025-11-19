def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board, row, col, num):
    # Row
    if num in board[row]:
        return False
    
    # Column
    for r in range(9):
        if board[r][col] == num:
            return False

    # 3×3 box
    br = (row // 3) * 3
    bc = (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False

    return True

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    r, c = empty

    for num in range(1, 10):
        if is_valid(board, r, c, num):
            board[r][c] = num

            if solve(board):
                return True

            board[r][c] = 0  # backtrack

    return False
