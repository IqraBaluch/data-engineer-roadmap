matrix = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]

# rows = len(matrix)
# cols = len(matrix[0])

# rotation = []
# for col in range(cols):
#     new_list = []
#     for r in range(rows):
#         new_list.append(matrix[r][col])
#     new_list.reverse()
#     rotation.append(new_list)
# print(new_list)
# print(rotation)

class Solution:
    def rotate(self, matrix):
        rotation = []
        rowss = len(matrix)
        colss = len(matrix[0])

        for col in range(colss):
            new = []
            for row in range(rowss):
                new.append(matrix[row][col])
            new.reverse()
            rotation.append(new)
        matrix[:] = rotation
        return matrix
    



assert Solution().rotate(matrix) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

a = [[7]]
assert Solution().rotate(a) == [[7]]

b = [[1,2],[3,4]] 
assert Solution().rotate(b) == [[3,1],[4,2]]
