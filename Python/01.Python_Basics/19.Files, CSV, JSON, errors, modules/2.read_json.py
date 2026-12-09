import json
with open("2.1 orders.json", 'r') as json_data:
    order = json.load(json_data)
    print(order)

    with open('2.2 copy_orders.json', 'w') as file:
        d = json.dump(order,file)