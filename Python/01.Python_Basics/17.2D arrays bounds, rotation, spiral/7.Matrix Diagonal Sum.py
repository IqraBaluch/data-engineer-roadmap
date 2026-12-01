mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]


total = 0

for i in range(len(mat)):
    part1 = mat[i][i]
    total = part1 + total

    part2 = mat[i][len(mat) - 1 - i]
    total = part2 + total
if len(mat) % 2 == 1:
    subtract = mat[len(mat) // 2][len(mat) // 2]
else:
    subtract = 0

print(total-subtract)


mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]


class Solution:
    def diagonalSum(self, mat):

        
        total = 0
        for i in range(len(mat)):
            val1 = mat[i][i]
            total = total + val1

            val2 = mat[i][len(mat)-1-i]
            total =total+val2
        # if len(mat)%2 ==1:
        #     sub = mat[len(mat)//2][len(mat)//2]
        #     total = total - sub
        #     return total
        # else:
        #     total = total-0

        if len(mat) % 2 == 1:
            subtract = mat[len(mat) // 2][len(mat) // 2]
        else:
            subtract = 0
        return total - subtract
b = [[5,4],[3,2]]
c = [[5]]
d = [
    [1,2,55],
    [11,22,105],
    [31,32,526]

]

assert Solution().diagonalSum(b) == 14
assert Solution().diagonalSum(c) == 5
assert Solution().diagonalSum(d) == 635


