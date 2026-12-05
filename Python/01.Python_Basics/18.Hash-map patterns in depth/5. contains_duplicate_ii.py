
class Solution: 
    def containsNearbyDuplicate(self,data,k):
        seen_records = {}

        for i in range(len(data)):
            # print(data[i])
            if data[i] in seen_records:
                if i-seen_records[data[i]] <= k:
                    return True

            seen_records[data[i]] = i
        else:
            return False


data = [1,0,1,1]
k = 1

print(Solution().containsNearbyDuplicate(data,k))
assert Solution().containsNearbyDuplicate([1, 0, 1, 1], 1) == True
assert Solution().containsNearbyDuplicate([1, 2, 3, 1], 2) == False
assert Solution().containsNearbyDuplicate([2, 2, 2], 2) == True

# data = [1,0,1,1]
# k = 1

# seen_records = {}

# for i in range(len(data)):
#     # print(data[i])
#     if data[i] in seen_records:
#         print(i, seen_records[data[i]])
#         if i-seen_records[data[i]] <= k:
            
#             print(True)
#         else:
#             print(False)
#     seen_records[data[i]] = i
#     if data[i] not in seen_records:
#         seen_records[data[i]] = i




