from solver import solve
from generator import generate_solved_board, make_puzzle

def print_board(board):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("-" * 22)
        row = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row += " | "
            row += str(board[r][c] or ".") + " "
        print(row)

def main():
    print("\nGenerating Sudoku...\n")
    solved = generate_solved_board()
    puzzle = make_puzzle(solved, holes=40)

    print("Puzzle:")
    print_board(puzzle)

    print("\nSolving...\n")
    solve(puzzle)
    print("Solution:")
    print_board(puzzle)

if __name__ == "__main__":
    main()
