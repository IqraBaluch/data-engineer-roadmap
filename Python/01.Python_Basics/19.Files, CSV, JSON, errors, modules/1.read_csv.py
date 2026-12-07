import csv
counter = 0
total = 0
with open( '0.data.csv', 'r') as file:
    # print(file.read())
    
    reader = csv.DictReader(file)
    for i in reader:
        print(i.get('amount',0))
        counter += 1

print(counter)
print(total)