# LeetCode 36: Valid Sudoku
#
# Approach: a Sudoku board is valid when no digit repeats in any row,
# any column, or any 3x3 box. The "." cells are empty and are skipped.
# Each check uses a fresh set called seen: if a digit is already in
# seen, we return False; otherwise we add it.
#   row_ok(row)              checks one row
#   col_ok(board, c)         checks column c
#   box_ok(board, box_r, box_c) checks one 3x3 box
#       box_r and box_c are the box numbers, each 0 to 2
#       rows go from box_r * 3 up to box_r * 3 + 3 (the stop is not included)
#       columns go from box_c * 3 up to box_c * 3 + 3
#
class Solution:
    def isValidSudoku(self, board):
    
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


# Time: O(1). Each of the three checks looks at all 81 cells once,
#   so 3 x 81 = 243 looks, and the board is always 9x9 (a fixed size).
#   For a general n x n board it would be O(n^2).
# Space: O(1). Each seen set holds at most 9 digits, and only one set
#   exists at a time.
#
# Slips: the "." check used r (a row number) instead of the cell;
#   used print(False) instead of return; box_r and box_c used in
#   the box loop before they were created; return True was inside the outer loop.