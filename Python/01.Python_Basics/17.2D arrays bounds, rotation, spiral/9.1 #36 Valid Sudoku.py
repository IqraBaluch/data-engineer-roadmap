class Solution:
    def isValidSudoku(board):
    
        # Part1: Check 1 row
        def row_ok(row):
            seen = set()
            for value in row:
                if value == '.':
                    continue
                if value in seen:
                    return False
                seen.add(value)
            return True


        #part 2: check every row using row_ok function


        # part 2: check column
        def col_ok(board,c):
            seen = set()
            for r in range(len(board)):
                if board[r][c] == '.':
                    continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])
            return True


        #part 3: box ok: check if every 3 * 3 box is valid or in valid

        def box_ok(board, box_r, box_c):
            seen = set()
            for r in range(box_r *3, box_r * 3 + 3):
                for c in range(box_c * 3 , box_c * 3 + 3):
                    value = board[r][c]
                    if value == '.':
                        continue
                    if value in seen:
                        return False
                    seen.add(value)
            return True



        # Part 4: check comlumns, rows and boxes are all valid or not

        def isValidSudoku(board):
            for row in board:
                if not row_ok(row):
                    return False
                
            for c in range(9):
                if not col_ok(board,c):
                    return False
                
            for box_r in range(3):
                for box_c in range(3):
                    if not box_ok(board, box_r, box_c):
                        return False

            return True
board = [
    ["5","3","2",".","7",".",".",".","."],
    ["6","2",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"],
]
print(Solution().isValidSudoku(board))
