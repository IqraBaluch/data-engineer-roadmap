import csv
count = 0
with open("0.1 orders.csv") as file:
    reader = csv.DictReader(file)

    for i in reader:
        count += 1
print(count)