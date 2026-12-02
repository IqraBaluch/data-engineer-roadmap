# Plan in words:
#   Pass 1: scan every cell; if it is 0, remember its row and its column (two sets). Change nothing.
#   Pass 2: for every cell, if its row is in rows OR its column is in cols, set it to 0.
#   Return: nothing (the matrix itself is changed).



# LC 73 Set Matrix Zeroes - Part 1 (find the zeros, change nothing yet)

m = [[1, 0, 2],
     [3, 4, 5],
     [6, 7, 8]]
class Solution():
    def setZeroes(self, matrix):
        a = matrix
        rows = set()   # rows that have a zero
        cols = set()   # columns that have a zero

        for row in range(len(a)):            # row = 0, 1, 2
            for col in range(len(a[0])):     # col = 0, 1, 2 for every row
                if a[row][col] == 0:         # look at ONE cell
                    rows.add(row)            # remember its row number
                    cols.add(col)            # remember its column number

        print(rows, cols)                    # expected: {0} {1}

# art 2: set the zeros.
        for row in range(len(a)):
            for col in range(len(a[0])):
                if row in rows or col in cols:
                    a[row][col] = 0
                      
# Other grids to try (change the grid at the top, run again):
f = [[1,1,1],[1,0,1],[1,1,1]]          #expected: {1} {1}
b = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]    #expected: {0} {0, 3}


# The three asserts for the whole problem (for later, with the class):
#
Solution().setZeroes(m)
assert m == [[1, 2], [3, 4]]
# #
Solution().setZeroes(b)
assert b == [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
#
Solution().setZeroes(f)
assert f == [[1,0,1],[0,0,0],[1,0,1]]


