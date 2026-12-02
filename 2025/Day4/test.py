import os

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')

def get_neighbors(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    count = 0
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
            count += 1
    return count


with open(TEST_INPUT_TXT) as f:
    grid = f.read().splitlines()

rows, cols = len(grid), len(grid[0])

print(grid)

part1 = sum(
    1 for r in range(rows) for c in range(cols)
    if grid[r][c] == '@' and get_neighbors(grid, r, c) < 4
)
print("Part 1:", part1)