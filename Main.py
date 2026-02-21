def print_grid(grid):
    print("\n🟢 SOLVED SUDOKU GRID 🟢")
    print("━" * 25)
    for i in range(9):
        for j in range(9):
            print(grid[i][j], end=" ")
            if (j + 1) % 3 == 0 and j < 8:
                print("|", end=" ")
        print()
        if (i + 1) % 3 == 0 and i < 8:
            print("━" * 21)
    print("━" * 25)
def find_empty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None
def is_valid(grid, row, col, num):
    if num in grid[row]:
        return False
    for i in range(9):
        if grid[i][col] == num:
            return False
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if grid[i][j] == num:
                return False
    return True
def solve_sudoku(grid):
    find = find_empty(grid)
    if not find:
        return True
    row, col = find
    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num
            if solve_sudoku(grid):
                return True
            grid[row][col] = 0
    return False
print("🌌 DARK MODE SUDOKU SOLVER 🌌")
print("Enter the Sudoku grid (use 0 for empty cells):\n")
sudoku = []
for i in range(9):
    row = list(map(int, input(f"Enter row {i+1} (9 numbers): ").split()))
    sudoku.append(row)
if solve_sudoku(sudoku):
    print_grid(sudoku)
else:
    print("❌ No solution exists for the given Sudoku.")
