
matrix = [[1], [2], [3]]

class Solution:
    def spiralOrder(self, matrix):
                
        top = 0
        bottom = len(matrix)-1 # 3-1 = 2 :indexs= 0,1,2 
        left = 0
        right = len(matrix[0])-1 # 3-1 = 2 :indexs= 0,1,2

        spiral = []
        while top <= bottom and left <= right:
            # top: left to right
            for step1 in range(left, right+1):
                # print(matrix[top][step1])
                spiral.append(matrix[top][step1])
            top = top +1

            # right: top to bottom
            for step2 in range(top, bottom+1): # top = 1, bottom = len(matrix) -1 : 3-1 = 2, bottom + 1 = 2 + 1 = 3 (1,2)
                #print("STEP2",step2)   # m[1][2] = 6, # m[2][2]
                spiral.append(matrix[step2][right])
            right = right - 1
            if top <= bottom:
                # bottom: right to left

                for step3 in range(right, left-1, -1 ): #1, -1,-1
                    spiral.append(matrix[bottom][step3])
                bottom = bottom -1

            #left:  bottom to top
            if left <= right:
                for step4 in range(bottom,top-1,-1):
                    spiral.append(matrix[step4][left])
                left = left + 1

        return spiral

assert Solution().spiralOrder(matrix) == [1, 2, 3]

b = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
assert Solution().spiralOrder(b) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
assert Solution().spiralOrder([[1,2,3]]) == [1, 2, 3]
