def first_unique(data):

    for k,v in data.items():
        if v == 1:
            return k
    return -1


def frequency_count(data):
    data_count = {}

    for val in data:
        data_count[val] = data_count.get(val,0)+1
        
    return data_count, first_unique(data_count)


print(frequency_count([1,1,2,2]))




# data = [1,2,2,1,3,5,4,5]
# count_of_data = {}

# for val in data:
#     count_of_data[val] = count_of_data.get(val,0) + 1

# for k,v in count_of_data.items():
#     # print(k,v)
#     if v == 1:
#         print(k,v)

# # print(count_of_data)