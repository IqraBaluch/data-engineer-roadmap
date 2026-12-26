data = [2,3,4,9,2]
if len(data) == 0:
    longest_cons_length = 0
else:
    longest_cons_length = 1
#current_length = 1
current = 0
start = 0
data = set(data)

for num in data:
    if num - 1 not in data:
        start = num
        print("START: ",start)
        current = start
        current_length = 1
        while current+1 in data:
            current = current + 1
            current_length += 1

        if current_length > longest_cons_length:
            longest_cons_length = current_length


print(longest_cons_length)