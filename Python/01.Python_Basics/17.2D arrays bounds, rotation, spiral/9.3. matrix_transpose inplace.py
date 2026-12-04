
# 1 transpose the matrix
# reverse it
# both need to be done in place
class Solution: 
    def rotate(self, matrix):
        m = matrix
        for i in range(len(m)):
            for j in range(i+1, len(m)):
                m[i][j], m[j][i] = m[j][i], m[i][j]
        for row in m:
            row.reverse()
        return m
    # whatever row number / i/ index value we are at, or column > that. i = 0. j =1, j=2
    # m[0][1], m[1][0]
m = [
    [3,4,1],
    [6,5,2],
    [9,8,7]
]
# [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
print(Solution().rotate(m))