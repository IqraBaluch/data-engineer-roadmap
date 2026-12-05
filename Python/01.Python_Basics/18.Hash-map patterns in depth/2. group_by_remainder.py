data = [4, 9, 5, 12, 8]
groups = {}

for val in data:
    key = val % 3
    if  key in groups:
        groups[key].append(val)
    else:
        groups[key] = [val]

print(groups)