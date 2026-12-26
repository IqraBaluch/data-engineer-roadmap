gain = [-5, 1, 5, 0, -7]

final_alti = 0
altitude = 0
for i in gain:
    altitude  = altitude +i
    if altitude > final_alti:
        final_alti = altitude
print(final_alti)