a = [1,2,3,4,5,6,7]

class NumArray:
    def __init__(self, nums):
        self.nums = nums


    def sumRange(self,left,right):
        total = 0
        for i in range(left, right+1):
            total = total +self.nums[i]
        return total

obj = NumArray(a)

print(obj.sumRange(1,3))

obj = NumArray([-2, 0, 3, -5, 2, -1])
assert obj.sumRange(0, 2) == 1
assert obj.sumRange(2, 5) == -1
assert obj.sumRange(0, 5) == -3