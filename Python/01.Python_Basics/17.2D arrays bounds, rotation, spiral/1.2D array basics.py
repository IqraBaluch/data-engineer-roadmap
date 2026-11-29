# normal python list / ID list/ ID array
a = [3,4,5,6,7] #"""This is a 1D list (one-dimensional list). It contains elements in one sequence. """

# ==== 2D ===: A 2D list is simply a list containing other lists.

a = [[3]]
b = [[1,2,3],
     [4,5,6]]

grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


"""
Exercise: Write Python code 
grid = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
]
1. Create the matrix shown above.
2. Store the number of rows in a variable called rows.
3. Store the number of columns in a variable called cols.
4. Print the value at row 2, column 3.
5. Print the entire second row.

"""

grid = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
]

rows = len(grid)
print(rows)
cols = len(grid[0])
print(cols)
print(grid[2][3]) # 120


print(grid[1])



# sales = [[5, 3, 8, 2],
#          [4, 6, 1, 7],
#          [9, 2, 5, 3]]

# for r in range(len(sales)):
#     for c in range(len(sales)):
#         print(sales[r][c])

# for r in range(3):
#     for c in range(4):
#         print(sales[r][c]) ## r = 0 and c = 0 sales[0][0] at round 1 || sales[0][1] outer loop 0 inner loop 1
