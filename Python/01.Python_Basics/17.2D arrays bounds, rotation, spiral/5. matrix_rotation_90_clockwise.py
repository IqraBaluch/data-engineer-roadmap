matrix = [
    [11, 22, 33],
    [12, 24, 34],
    [55, 66, 77]
]

"""
Rotate a matrix 90 degrees clockwise.

The program uses two steps:

1. Transpose the matrix:
   - Convert rows into columns.
   - Use nested loops to access each matrix element.
   - The number of rows and columns is calculated dynamically
     using len().

2. Reverse each row of the transposed matrix:
   - Use a for loop to visit each row.
   - Apply the reverse() method to reverse the elements.

The final result is the original matrix rotated 90 degrees clockwise.

Example:
    Input:
        [
            [11, 22, 33],
            [12, 24, 34],
            [55, 66, 77]
        ]

    Output:
        [
            [55, 12, 11],
            [66, 24, 22],
            [77, 34, 33]
        ]
"""

rows = len(matrix)
cols = len(matrix[0])

transposed = []
for j in range(cols):
    new_list = []

    for i in range(rows):
        new_list.append(matrix[i][j])
    transposed.append(new_list)

for row in transposed:
    row.reverse()
print(transposed)
