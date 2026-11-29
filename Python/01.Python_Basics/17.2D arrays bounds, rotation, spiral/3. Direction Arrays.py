directions = [
    (1,0), #Down
    (-1,0), #Up
    (0,1), # right
    (0,-1) #left
]

# valid bounds 0,1,2
rows = 3
cols = 3

# current position
row = 0
col = 0


# loop through directions

for direct in directions:
    dr,dc = direct
    new_row = dr + row
    new_col = dc +  col

    if new_row >= 0 and new_row < rows and new_col >= 0 and new_col < cols:
        print(new_row,new_col)
    else:
        print("INVALID: OUT OF VALID BOUND")
