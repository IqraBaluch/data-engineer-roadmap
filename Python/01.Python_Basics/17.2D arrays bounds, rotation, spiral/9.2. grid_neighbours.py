grid = [[1,2,3],
        [4,5,6],
        [7,8,9]]

directions = [
    (-1,0), #up
    (1,0), #bottom
    (0,1), #right
    (0,-1)  #left
]

row = 1
col = 1

neighbers = []
for dr,dc in directions:
    #print(dr,dc)
    new_row = row + dr
    new_col = col + dc

    if new_row <0 or new_row >= len(grid) or new_col < 0 or new_col >= len(grid[0]):
        continue
    neighbers.append(grid[new_row][new_col]) 
print(neighbers)
    