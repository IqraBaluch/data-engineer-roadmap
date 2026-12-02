
# # Part1: Check 1 row
# def row_ok(row):
#     seen = set()
#     for value in row:
#         if value == '.':
#             continue
#         if value in seen:
#             return False
#         seen.add(value)
#     return True
# print(row_ok([1,4,6,7,7]))

# #part 2: check every row using row_ok function

# board = [[1,2,3],[4,5,6],[7,8,9]]

# for row in board:
#     print(row)
#     if not row_ok(row):
#         print(row)
#         print(False)
# print(True)

# # part 3: check column
# def col_ok(board,c):
#     seen = set()
#     for r in range(len(board)):
#         if board[r][c] == '.':
#             continue
#         if board[r][c] in seen:
#             return False
#         seen.add(board[r][c])
#     return True

# # Part 4: check if all comlumns are valid or not

# def is_valid(board):
#     for row in board:

#         if not row_ok(row):
#             return False
#     for c in range(9):
#         if not col_ok(board,c):
#             return False
#     return True


class Solution:
    def row_ok(self, row):
        seen = set()
        for value in row:
            if value == ".":
                continue
            if value in seen:
                return False
            seen.add(value)
        return True

    def col_ok(self, board, c):
        seen = set()
        for r in range(len(board)):
            if board[r][c] == ".":
                continue
            if board[r][c] in seen:
                return False
            seen.add(board[r][c])
        return True

    def box_ok(self, board, box_r, box_c):
        seen = set()
        for r in range(box_r * 3, box_r * 3 + 3):
            for c in range(box_c * 3, box_c * 3 + 3):
                value = board[r][c]
                if value == ".":
                    continue
                if value in seen:
                    return False
                seen.add(value)
        return True

    def isValidSudoku(self, board):
        for row in board:
            if not self.row_ok(row):
                return False
        for c in range(9):
            if not self.col_ok(board, c):
                return False
        for box_r in range(3):
            for box_c in range(3):
                if not self.box_ok(board, box_r, box_c):
                    return False
        return True