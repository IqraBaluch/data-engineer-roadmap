matrix = [

    [10,20],
    [30,40],
    [50,60]
]

first_row = []
second_row = []
transposed = []
for i in range(len(matrix)):
    print(matrix[i][0])
    first_row.append(matrix[i][0])
    second_row.append(matrix[i][1])


transposed.append(first_row)
transposed.append(second_row)
print(transposed)

# build the transpose dynamically
transposes = []
rows = len(matrix)
cols = len(matrix[0])
print(rows,cols)

for j in range(cols):
    new_row = []

    for i in range(rows):
        new_row.append(matrix[i][j])
    transposes.append(new_row)

print(transposes)