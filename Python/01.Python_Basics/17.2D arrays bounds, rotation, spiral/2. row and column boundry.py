grid = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
"""

Write an if-else statement that:

1. Checks whether row and col are within valid bounds.
2. If valid, prints grid[row][col].
3. Otherwise, prints "Invalid position".

"""
rows = len(grid)
cols = len(grid[0])

row = 3
col = 1


if row >= 0 and row < rows and col >= 0 and col < cols:
    print(grid[row][col])
else:
    print("INVALID")