data = [1,2,5,6] 
target = 11
def two_sum(data, target):
    seen = {}
    for val in range(len(data)):
        compliment = target - data[val]

        if compliment in seen:
            return [seen[compliment], val]
        if compliment not in seen:
                    seen[data[val]] = val

print(two_sum([3, 2, 4],6))