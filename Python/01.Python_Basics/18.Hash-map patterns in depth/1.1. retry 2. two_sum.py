
def two_sum(data, target):
    store = {}

    for val in range(len(data)):

        compliment= target - data[val]

        if compliment in store:
            return [store[compliment],val]

        if compliment not in store:
            # print(val)
            store[data[val]] = val
    return []
print(two_sum([],0))