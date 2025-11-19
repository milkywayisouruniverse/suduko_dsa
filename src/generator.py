import random
from solver import is_valid, find_empty, solve

def generate_solved_board():
    board = [[0] * 9 for _ in range(9)]

    def fill():
        empty = find_empty(board)
        if not empty:
            return True
        r, c = empty

        nums = list(range(1, 10))
        random.shuffle(nums)

        for num in nums:
            if is_valid(board, r, c, num):
                board[r][c] = num
                if fill():
                    return True
                board[r][c] = 0
        
        return False

    fill()
    return board

def make_puzzle(board, holes=40):
    puzzle = [row[:] for row in board]
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    removed = 0
    for r, c in cells:
        if removed >= holes:
            break
        puzzle[r][c] = 0
        removed += 1

    return puzzle
